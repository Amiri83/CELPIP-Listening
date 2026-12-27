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

## Edit a test
Each test has its own folder. Edit on GitHub, commit to `main`, and the app picks it up the next time it opens online.

| File | What it is |
|---|---|
| `tests/<id>/test.json` | transcript with line timings, questions, options, explanations |
| `tests/<id>/notes.txt` | sample notes: `M` or `W` first, `--` between recordings, `#3` if the note answers question 3 |
| `tests/<id>/<id>_0.mp3`, `_1`, `_2` | conversation recordings |
| `tests/<id>/<id>_i.mp3`, `_q0`... | introduction and spoken questions |

Ids: `h` Task 1, `b` Task 2, `c` Task 3. Changing the spoken words in `test.json` does not change the recording: edit the `content_*.py` file and render it again (see below).

On each push to `tests/`, the workflow `publish.yml` runs `pack.py`, which checks every file and stops with the file name and line if something is wrong. It then updates the `packs` branch, which the app reads. If a recording changed, the app asks to download that pack again.

## Other files
- `content_*.py`: scripts for the voices. `tts.py`: renders them into `tests/`
- `pack.py`: builds `dist/` and `assets/data.js`
- `assets/index.html`: the app. `android/`: WebView shell and downloader. `build.sh`: builds the APK without Gradle
- Branches: `main` source, `packs` what the app downloads, `apk` the latest APK

## Build
```
KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
```
Bump `versionCode` in `android/AndroidManifest.xml` for each release, and sign with the same key or the phone will refuse the update.

## Add tests
1. Add a set to a `content*.py` file, then check it: `python3 tts.py -1 content_new`
2. `pip install kokoro-onnx soundfile`, then put `kokoro-v1.0.onnx` (saved as `k32.onnx`) and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `../tts/`
3. `python3 tts.py 0 content_new && python3 tts.py 1 content_new`, write `tests/<id>/notes.txt`, then `python3 pack.py`
