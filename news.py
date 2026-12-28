"""Reads the Task 4 reports again in a newsreader's voice, from the text in tests/n*/test.json. Only the recording and its timings change.
Usage: python3 news.py n1 n2 ...   Needs kokoro-onnx, soundfile and praat-parselmouth; model files as in README.md."""
import json, os, random, subprocess, sys
import numpy as np, onnxruntime as rt, parselmouth as pm, soundfile as sf
from kokoro_onnx import Kokoro
from parselmouth.praat import call

R = os.environ.get('KOKORO', '../tts') + '/'; SR = 24000
# voice: speed, how much wider the pitch moves
VOICES = {'am_michael': (1.17, 1.3), 'af_heart': (1.05, 1.3), 'am_fenrir': (.91, 1.0), 'af_bella': (1.06, 1.2)}
OPEN = ['Good evening. Here is the local news.', 'Good morning. Here are the top stories.', 'Now to the local news.', "Good evening, and welcome to the six o'clock news.", 'Good afternoon. Here is the news.']
o = rt.SessionOptions(); o.intra_op_num_threads = 1
k = Kokoro.from_session(rt.InferenceSession(R + 'k32.onnx', o, providers=['CPUExecutionProvider']), R + 'voices-v1.0.bin')


def read(text, voice, first=False, last=False):
    speed, wide = VOICES[voice]; V = k.get_voice_style(voice)
    # one fixed style, the one the model uses for long read-aloud text: every sentence keeps the same steady delivery
    a, _ = k.create(text, voice=np.repeat(V[420:421], len(V), 0), speed=speed * (.95 if last else 1)); a = a.astype('float64')
    s = pm.Sound(a, SR); m = call(s, 'To Manipulation', .01, 65, 420); t = call(m, 'Extract pitch tier'); n = call(t, 'Get number of points')
    if n > 5:
        p = [(call(t, 'Get time from index', i), call(t, 'Get value at index', i)) for i in range(1, n + 1)]
        mid = np.median([f for _, f in p]); d = p[-1][0]; call(t, 'Remove points between', 0, d + 1)
        for x, f in p:
            y = 12 * np.log2(f / mid); y = np.clip(y * wide, -9, 9.5)
            y += .9 - 2.0 * x / d - (1.6 * max(0, (x - (d - .45)) / .45))  # starts high, steps down, closes firmly
            call(t, 'Add point', x, float(mid * 2 ** (y / 12)))
        call([t, m], 'Replace pitch tier'); a = call(m, 'Get resynthesis (overlap-add)').values[0]
    return a * (.09 / np.sqrt(np.mean(a[abs(a) > .01] ** 2)))


def render(sid, voice, out=None):
    p = f'tests/{sid}/test.json'; d = json.load(open(p)); sec = d['secs'][0]; L = [l[1] for l in sec['lines']]; r = random.Random(sid); had = L[0] in OPEN
    if not had: L.insert(0, OPEN[(int(sid[1:]) - 1) % len(OPEN)])
    buf, lines, t = [np.zeros(int(.4 * SR))], [], .4
    for i, x in enumerate(L):
        a = read(x, voice, last=i == len(L) - 1); n = len(a) / SR; lines.append([0, x, round(t, 2), round(t + n, 2)])
        g = .45 if i == 0 else r.uniform(.12, .28); buf += [a, np.zeros(int(g * SR))]; t += n + g
    wav = f'/tmp/{sid}_news.wav'; sf.write(wav, np.clip(np.concatenate(buf), -.98, .98), SR)
    # studio sound: no rumble, clearer consonants, even loudness
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-af', 'highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1:g=3.5,acompressor=threshold=-20dB:ratio=3.5:attack=5:release=90:makeup=2,loudnorm=I=-19:TP=-2:LRA=5', '-ar', '24000', '-ac', '1', '-b:a', '40k', out or f'tests/{sid}/{sid}_0.mp3'], check=True); os.remove(wav)
    if not out:
        sec['lines'] = lines; sec['dur'] = round(t, 1); d['who'] = ['M' if voice[1] == 'm' else 'W']
        if not had:
            for q in sec['qs']: q['e'] += 1
        json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
    print(sid, voice, round(t, 1), 's', round(sum(len(x.split()) for x in L) / t * 60), 'wpm', flush=True)


if __name__ == '__main__':
    V = list(VOICES)
    for s in sys.argv[1:]: render(s, V[(int(s[1:]) - 1) % 4])
