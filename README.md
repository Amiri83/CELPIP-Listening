# CELPIP-Listening

Practice for CELPIP Listening Tasks 1 to 6: an offline Android app and the same thing in a browser. 100 original tests: 20 each for Tasks 1 to 4, 10 each for Tasks 5 and 6.

- **Web:** https://amiri83.github.io/CELPIP-Listening/
- **Android:** https://github.com/Amiri83/CELPIP-Listening/raw/apk/listening-trainer.apk

Not affiliated with CELPIP or Prometric. No official test material, name or logo is used in the app.

## Test format
Follows the official [Listening Pro Study Pack 2026](https://www.celpip.ca/wp-content/uploads/2026/03/Listening-Pro-Study-Pack-2026.pdf): everything played once, 4 written choices. In Tasks 1-3 the questions are heard and not shown, with 30 seconds each. In Tasks 4-6 written sentences are completed on one screen with one shared timer, 30 seconds per question.

| Task | Recordings | Questions |
|---|---|---|
| 1 Problem Solving | 3 sections of about 1-1.5 min | 8 (3, 3, 2) |
| 2 Daily Life Conversation | 1 of about 1.5-2 min | 5 |
| 3 Information | 1 of about 2-2.5 min | 6 |
| 4 News Item | 1 of about 1.5 min | 5 |
| 5 Discussion | 1 of about 1.5 min, 3 speakers with photos | 8 |
| 6 Viewpoints | 1 of about 3 min | 6 |

Practice: pick the task and the test. Exam: one test from each task in a row, picked by the app.
Every wrong option reuses something said in the recording, and the review explains each trap.
Voices are synthetic North American English (Kokoro-82M). Picture-choice questions are not included.
The official Task 5 is a video. Here it is three still photos, and the one who speaks gets a frame. The people do not exist: the photos were generated with StyleGAN2 trained on FFHQ, which is for non-commercial use.

## Progress on two devices
Results stay on the device. To share them, open Progress on each device and paste a GitHub token that has only the `gist` permission. The app then keeps `celpip-progress.json` in a secret gist in that account and merges both sides. No token is stored in this repository.

## Edit a test
Each test has its own folder. Edit on GitHub, commit to `main`, and the app picks it up the next time it opens online.

| File | What it is |
|---|---|
| `tests/<id>/test.json` | transcript with line timings, questions, options, explanations |
| `tests/<id>/notes.txt` | sample notes: `M`, `W`, `N` (one speaker) or `1`, `2`, `3` (left, middle, right in Task 5) first, `--` between recordings, `#3` if the note answers question 3 |
| `tests/<id>/notes.png` | the same notes as a handwritten page. Drawn from `notes.txt` by `draw_notes.py`, so edit the text and not the picture |
| `tests/<id>/<id>_0.mp3`, `_1`, `_2` | conversation recordings |
| `tests/<id>/<id>_p0.jpg`, `_p1`, `_p2` | Task 5 photos: left, middle, right. Replace them with any square JPG |
| `tests/<id>/<id>_i.mp3`, `_q0`... | introduction and spoken questions |

Ids: `h` Task 1, `b` Task 2, `c` Task 3, `n` Task 4, `g` Task 5, `v` Task 6. Changing the spoken words in `test.json` does not change the recording: edit the `content_*.py` file and render it again (see below).

On each push to `tests/`, the workflow `publish.yml` runs `pack.py`, which checks every file and stops with the file name and line if something is wrong. It then updates the `packs` branch, which the app reads, and the `gh-pages` branch, which is the website. If a recording changed, the app asks to download that pack again.

## Other files
- `content_*.py`: scripts for the voices. `tts.py`: renders them into `tests/`. `news.py`: reads Task 4 in a newsreader's voice, run it after `tts.py`
- `draw_notes.py`: draws the handwritten notes. `fonts/pen.ttf` is Nanum Pen (SIL Open Font License)
- `pack.py`: builds `dist/` and `assets/data.js`
- `assets/index.html`: the app. `android/`: WebView shell and downloader. `build.sh`: builds the APK without Gradle
- Branches: `main` source, `packs` what the app downloads, `gh-pages` the website, `apk` the latest APK

## Build
```
KEYSTORE=/path/key.jks KEYPASS=... ./build.sh
```
Bump `versionCode` in `android/AndroidManifest.xml` for each release, and sign with the same key or the phone will refuse the update.

## Add tests
1. Add a set to a `content*.py` file, then check it: `python3 tts.py -1 content_new`
2. `pip install kokoro-onnx soundfile`, then put `kokoro-v1.0.onnx` (saved as `k32.onnx`) and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `../tts/`
3. `python3 tts.py 0 content_new && python3 tts.py 1 content_new`, write `tests/<id>/notes.txt`, then `python3 pack.py`
