"""Turns tests/ into what the app reads: assets/data.js (bundled) and dist/ (published on the `packs` branch).
tests/<id>/test.json   questions, transcript and line timings
tests/<id>/notes.txt   sample notes
tests/<id>/notes.png   the same notes as a handwritten page, drawn from notes.txt
tests/<id>/*.mp3       recordings
dist/data2.json has all texts and notes, dist/t*.zip the recordings of up to 10 tests, dist/notes-*.zip the note pictures."""
import glob, hashlib, io, json, os, re, time, zipfile
import draw_notes

MIN_APP = 8  # versionCode of the oldest app that understands this data


def notes(sid, n):
    """M/W = the man/the woman, N = a news item, a line with -- separates recordings, #n marks a note that answers question n."""
    secs, seen = [[]], set()
    for k, line in enumerate(open(f'tests/{sid}/notes.txt', encoding='utf-8').read().strip().splitlines(), 1):
        line = line.strip()
        if not line: continue
        if line == '--': secs.append([]); continue
        m = re.match(r'([MWN]) (.+?)(?: #(\d+))?$', line)
        if not m: raise SystemExit(f'tests/{sid}/notes.txt line {k}: start with "M ", "W " or "N ": {line!r}')
        q = int(m[3] or 0); seen.add(q); secs[-1].append([m[1], m[2], q])
    miss = set(range(1, n + 1)) - seen
    if miss: raise SystemExit(f'tests/{sid}/notes.txt: no note is marked for question {sorted(miss)}')
    return secs


def key(p):
    m = re.search(r'/([a-z])(\d+)/', p); return 'hbcn'.index(m[1]), int(m[2])


S = []
for p in sorted(glob.glob('tests/*/test.json'), key=key):
    s = json.load(open(p, encoding='utf-8')); d = os.path.dirname(p); n = sum(len(x['qs']) for x in s['secs'])
    want = [f"{s['id']}_i"] + [f"{s['id']}_{i}" for i in range(len(s['secs']))] + ([f"{s['id']}_q{i}" for i in range(n)] if s.get('task', 1) < 4 else [])
    for f in want:
        if not os.path.exists(f'{d}/{f}.mp3'): raise SystemExit(f'{d}/{f}.mp3 is missing')
    for q in (q for x in s['secs'] for q in x['qs']):
        if len(set(q['o'])) != 4 or not 0 <= q['a'] < 4: raise SystemExit(f"{p}: check the options of {q['q']!r}")
    s['notes'] = notes(s['id'], n)
    if len(s['notes']) != len(s['secs']): raise SystemExit(f'{d}/notes.txt: needs {len(s["secs"])} parts separated by --')
    if draw_notes.draw(s['id'], s['notes'], open(f'{d}/notes.txt', encoding='utf-8').read()): print('drew', f'{d}/notes.png')
    S.append(s)

os.makedirs('dist', exist_ok=True); packs = []


def add(name, files, **info):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_STORED) as z:
        for as_, f in files: z.writestr(zipfile.ZipInfo(as_, (2026, 1, 1, 0, 0, 0)), open(f, 'rb').read())
    h = hashlib.sha256(b.getvalue()).hexdigest(); n = f'{name}-{h[:10]}.zip'
    open('dist/' + n, 'wb').write(b.getvalue())
    packs.append(dict(f=n, size=len(b.getvalue()), sha=h, **info))


for t in sorted({s.get('task', 1) for s in S}):
    a = [s for s in S if s.get('task', 1) == t]
    for i in range(0, len(a), 10):
        ids = [s['id'] for s in a[i:i+10]]
        add(f't{t}-{i//10+1:02d}', [(os.path.basename(f), f) for d in ids for f in sorted(glob.glob(f'tests/{d}/{d}_*.mp3'))], task=t, a=i + 1, b=i + len(ids), ids=ids)
add('notes', [(f"{s['id']}_n.png", f"tests/{s['id']}/notes.png") for s in S], kind='notes', ids=[s['id'] for s in S])
keep = {p['f'] for p in packs}
for f in glob.glob('dist/*.zip'):
    if os.path.basename(f) not in keep: os.remove(f)
j = json.dumps(dict(v=int(time.time()), min=MIN_APP, sets=S, packs=packs), ensure_ascii=False, separators=(',', ':'))
open('assets/data.js', 'w', encoding='utf-8').write('const BUNDLED=' + j + ';\n'); open('dist/data2.json', 'w', encoding='utf-8').write(j)
print(len(S), 'tests', len(packs), 'packs', round(sum(p['size'] for p in packs) / 1e6, 1), 'MB')
