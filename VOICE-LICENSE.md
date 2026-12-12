# Daniela voice model attribution

The Spanish audio workflow uses the **Daniela** Piper voice model:

- Model: [Dancenteno/voz-daniela-piper](https://huggingface.co/Dancenteno/voz-daniela-piper)
- Model files: `es_AR-daniela-mejor_mos-medium.onnx` and its matching `.onnx.json` configuration
- Voice: female, Argentine Spanish (`es_AR`), medium quality, 22,050 Hz
- Model author: Daniel Centeno (Dancenteno)
- License: [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/)

Attribution from the model card: the voice derives from the original `es_AR-daniela-high` voice in the Piper voices collection. The corrected/retrained medium model was created by Daniel Centeno. The model card states that adaptations and redistributed versions must retain attribution and be shared under the same license.

Piper runtime: [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl), installed from PyPI as `piper-tts`.

This file records the voice model attribution; it does not change the license or ownership of the three supplied Spanish text sources.

The generated preview and release bundle are produced by the repository's GitHub Actions workflow; the voice model itself is downloaded at build time and is not committed to this repository.
