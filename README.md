# tts

Text to speech with Inworld, run by GitHub Actions.

- Put the text in `script/part-01.txt`, `part-02.txt`, … (at most 2000 characters each).
- Pushing a change runs the **Text to speech** workflow.
- The joined audio is saved as `output/presentation.mp3`.

Needs the Actions secret `INWORLD` (an Inworld API key). The voice is set in the workflow.

## Novel to audio

Actions tab → **Novel to audio** → **Run workflow**. Paste the first chapter's link and the number of
chapters (default 20). It follows each page's "next chapter" link, reads it with Piper (voice Ryan)
and saves one MP3 per chapter in `output/novels/`.

For personal listening: keep this repo private and only use pages you are allowed to access.
