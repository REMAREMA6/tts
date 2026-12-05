# tts

Text to speech with Inworld, run by GitHub Actions.

- Put the text in `script/part-01.txt`, `part-02.txt`, … (at most 2000 characters each).
- Pushing a change runs the **Text to speech** workflow.
- The joined audio is saved as `output/presentation.mp3`.

Needs the Actions secret `INWORLD` (an Inworld API key). The voice is set in the workflow.
