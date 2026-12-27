# CELPIP-Listening

Offline Android app for practising CELPIP Listening Tasks 1 to 3. 60 original tests, 20 per task.
Not affiliated with CELPIP or Prometric. No official test material, name or logo is used in the app.

## Test format
Follows the official [Listening Pro Study Pack 2026](https://www.celpip.ca/wp-content/uploads/2026/03/Listening-Pro-Study-Pack-2026.pdf): questions heard and not shown, 4 written choices, 30 seconds each, everything played once.

| Task | Recordings | Questions |
|---|---|---|
| 1 Problem Solving | 3 sections of about 1-1.5 min | 8 (3, 3, 2) |
| 2 Daily Life Conversation | 1 of about 1.5-2 min | 5 |
| 3 Information | 1 of about 2-2.5 min | 6 |

Practice: pick the task and the test. Exam: one test from each task in a row, picked by the app.
Every wrong option reuses something said in the recording, and the review explains each trap in Persian.
Voices are synthetic North American English (Kokoro-82M). Picture-choice questions are not included.

## Layout
- `content_hard*.py`, `content_t2*.py`, `content_t3*.py`: dialogues, questions, Persian explanations
- `tts.py`: checks the content and renders the audio
- `audio/`, `wav/*.json`: rendered mp3s and line timings
- `pack.py`: writes `assets/data.js` and `dist/` (zip packs of 10 tests plus `data.json`)
- `assets/`: the app itself (one HTML page and the test texts)
- `android/`: WebView shell and the pack downloader (`Packs.java`); internet permission only
- `build.sh`: builds and signs the APK without Gradle

## Branches
- `main`: source
- `packs`: contents of `dist/`. The app downloads audio from here once and keeps it on the phone
- `apk`: the latest installable APK

To publish new tests, copy `dist/*` to the `packs` branch and push. "Check for new tests" in the app picks them up, so no new APK is needed.

## Build
```
KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
```
Bump `versionCode` in `android/AndroidManifest.xml` for each release, and sign with the same key or the phone will refuse the update.

## Add tests
1. Add a set to a `content*.py` file, then check it: `python3 tts.py -1 content_new`
2. `pip install kokoro-onnx soundfile`, then put `kokoro-v1.0.onnx` (saved as `k32.onnx`) and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `../tts/`
3. `python3 tts.py 0 content_new && python3 tts.py 1 content_new`, then `python3 pack.py`
