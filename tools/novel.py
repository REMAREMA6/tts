"""Fetch chapters by following "next chapter" links and read each one aloud with Piper."""
import os, re, subprocess, sys, time
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin, urlparse

import requests
import trafilatura
from bs4 import BeautifulSoup

VOICE = "en_US-joe-medium"
AGENT = "novel-to-audio/1.0 (personal use)"
session = requests.Session()
session.headers["User-Agent"] = AGENT
robots = {}


def stop(message):
    print(f"::error::{message}")
    sys.exit(1)


def allowed(url):
    root = "{0.scheme}://{0.netloc}".format(urlparse(url))
    if root not in robots:
        rules = robotparser.RobotFileParser()
        try:
            r = session.get(root + "/robots.txt", timeout=30)
            rules.parse(r.text.splitlines() if r.ok else [])
        except requests.RequestException:
            rules.parse([])
        robots[root] = rules
    return robots[root].can_fetch(AGENT, url)


def fetch(url):
    if not allowed(url):
        stop("This site's robots.txt does not allow automated fetching of that page.")
    try:
        r = session.get(url, timeout=60)
    except requests.RequestException as e:
        stop(f"Could not reach the page: {type(e).__name__}")
    if not r.ok:
        stop(f"The site answered {r.status_code}. It may block automated visits.")
    if "charset" not in r.headers.get("content-type", ""):
        r.encoding = r.apparent_encoding
    return r.url, r.text


def next_link(soup, url):
    def ok(tag):
        href = (tag.get("href") or "").strip()
        if not href or href.startswith(("#", "javascript:")):
            return None
        full = urljoin(url, href).split("#")[0]
        return full if urlparse(full).netloc == urlparse(url).netloc and full != url else None

    tags = soup.find_all(["a", "link"], href=True)
    tests = [
        lambda t: re.fullmatch(r"[\s«»<>→›-]*next(\s+chapter)?[\s«»<>→›-]*", t.get_text(" ", strip=True), re.I),
        lambda t: re.search(r"next[_-]?(chap|chapter|page)?\b", " ".join([t.get("id", ""), *t.get("class", [])]), re.I),
        lambda t: "next" in (t.get("rel") or []),
        lambda t: re.search(r"next chapter", f"{t.get('title', '')} {t.get('aria-label', '')} {t.get_text(' ')}", re.I),
    ]
    for test in tests:
        for tag in tags:
            if test(tag) and ok(tag):
                return ok(tag)
    return None


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "chapter"


def main():
    url = os.environ["START_URL"].strip()
    count = os.environ.get("COUNT", "20").strip()
    if not url.startswith(("http://", "https://")):
        stop("The link must start with http:// or https://")
    if not count.isdigit() or not 1 <= int(count) <= 50:
        stop("Number of chapters must be from 1 to 50.")
    folder = Path("output/novels") / slug(os.environ.get("NAME", "") or urlparse(url).netloc)
    folder.mkdir(parents=True, exist_ok=True)
    seen, made = set(), 0
    for number in range(1, int(count) + 1):
        url, html = fetch(url)
        seen.add(url)
        soup = BeautifulSoup(html, "html.parser")
        heading = soup.find("h1") or soup.find("h2") or soup.title
        title = heading.get_text(" ", strip=True) if heading else f"Chapter {number}"
        text = trafilatura.extract(html, include_comments=False, include_tables=False, favor_precision=True) or ""
        if len(text) < 500:
            stop(f"Page {number} gave only {len(text)} characters of story. The page may need JavaScript, a login, or a site-specific fix.")
        if not text.lstrip().startswith(title):
            text = f"{title}.\n\n{text}"
        name = f"{number:02d}-{slug(title)}"
        wav, mp3 = folder / f"{name}.wav", folder / f"{name}.mp3"
        subprocess.run(["python", "-m", "piper", "-m", VOICE, "--data-dir", "voices", "-f", str(wav)],
                       input=text.replace("\n", " \n"), text=True, check=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-ac", "1", "-b:a", "48k", str(mp3)], check=True)
        wav.unlink()
        made += 1
        print(f"{number}/{count}: {mp3.name} ({len(text)} characters)", flush=True)
        if number == int(count):
            break
        following = next_link(soup, url)
        if not following or following in seen:
            print(f"::warning::No further 'next chapter' link found. Made {made} chapter(s).")
            break
        url = following
        time.sleep(3)  # be gentle with the site


if __name__ == "__main__":
    main()
