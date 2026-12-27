# CELPIP-Listening

Offline Android app for practising CELPIP Listening Part 1 (Listening to Problem Solving). 30 original tests, 240 questions.
Not affiliated with CELPIP or Prometric. No official test material is used.

## Test format
Follows the official [Listening Pro Study Pack 2026](https://www.celpip.ca/wp-content/uploads/2026/03/Listening-Pro-Study-Pack-2026.pdf): one man and one woman who don't know each other, 3 recordings of about 1 to 1.5 minutes, 2-3 questions after each (8 in all), questions heard and not shown, 4 written choices, 30 seconds each, everything played once.
Voices are synthetic North American English (Kokoro-82M). Picture-choice questions are not included.

## Layout
- `content*.py`: dialogues, questions, Persian explanations
- `tts.py`: checks the content and renders the audio
- `pack.py`: writes `assets/data.js`
- `assets/`: the app itself (one HTML page, data, mp3)
- `android/`: WebView shell, no permissions
- `build.sh`: builds and signs the APK without Gradle

## Build
```
KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
```
Bump `versionCode` in `android/AndroidManifest.xml` for each release, and sign with the same key or the phone will refuse the update.

## Add tests
1. Add a set to a `content*.py` file, then check it: `python3 tts.py -1 content5`
2. `pip install kokoro-onnx soundfile`, then put `kokoro-v1.0.onnx` (saved as `k32.onnx`) and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `../tts/`
3. `python3 tts.py 0 content5 && python3 tts.py 1 content5`, then `python3 pack.py`
