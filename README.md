# Spanish text-to-speech

Generate the three Spanish books with the same Piper voice: **Daniela** (female, Argentine Spanish, medium quality, 22,050 Hz).

## Sources

- Spanish 1: `script/spanish-source.txt`
- Spanish 2: `script/spanish2-source.txt`
- Spanish 3: `script/spanish3-source.txt`

The first source is already present in the repository and matches the uploaded `Spanish-1.txt` by file size (22,223 bytes), opening and ending text.

## Generate the audio

The **Text to speech** GitHub Actions workflow runs on pushes to the source/workflow files or manually from Actions. It installs Piper, downloads the Daniela ONNX model, synthesizes each full source, converts the WAV output to MP3, validates the audio, and publishes a ZIP release containing:

```
Spanish/
├── Spanish 1.mp3
├── Spanish 2.mp3
└── Spanish 3.mp3
```

No Inworld API key or paid TTS credits are required.

## Voice and attribution

The Daniela voice model is provided by Daniel Centeno at [Dancenteno/voz-daniela-piper](https://huggingface.co/Dancenteno/voz-daniela-piper) and is licensed CC BY-SA 4.0. The model card credits the original `es_AR-daniela-high` voice from the Piper voices collection. See [VOICE-LICENSE.md](VOICE-LICENSE.md) for attribution and license details.

## Novel to audio

Actions tab → **Novel to audio** → **Run workflow**. Paste the first chapter's link and the number of chapters (default 20). It follows each page's "next chapter" link, reads it with Piper (voice Ryan), and saves one MP3 per chapter in `output/novels/`.

For personal listening: keep this repo private and only use pages you are allowed to access.
