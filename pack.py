"""Turns tests/ into what the app reads: assets/data.js (bundled) and dist/ (published on the `packs` branch).
tests/<id>/test.json   questions, transcript and line timings
tests/<id>/notes.txt   sample notes
tests/<id>/*.mp3       recordings
dist/data.json has all texts and notes; each dist/*.zip has the recordings of up to 10 tests."""
import glob, hashlib, io, json, os, re, time, zipfile


def notes(sid, n):
    """M/W = the man/the woman, a line with -- separates recordings, #n marks a note that answers question n."""
    secs, seen = [[]], set()
    for k, line in enumerate(open(f'tests/{sid}/notes.txt', encoding='utf-8').read().strip().splitlines(), 1):
        line = line.strip()
        if not line: continue
        if line == '--': secs.append([]); continue
        m = re.match(r'([MW]) (.+?)(?: #(\d+))?$', line)
        if not m: raise SystemExit(f'tests/{sid}/notes.txt line {k}: start with "M " or "W ": {line!r}')
        q = int(m[3] or 0); seen.add(q); secs[-1].append([m[1], m[2], q])
    miss = set(range(1, n + 1)) - seen
    if miss: raise SystemExit(f'tests/{sid}/notes.txt: no note is marked for question {sorted(miss)}')
    return secs


def key(p):
    m = re.search(r'/([a-z])(\d+)/', p); return 'hbc'.index(m[1]), int(m[2])


S = []
for p in sorted(glob.glob('tests/*/test.json'), key=key):
    s = json.load(open(p, encoding='utf-8')); d = os.path.dirname(p); n = sum(len(x['qs']) for x in s['secs'])
    want = [f"{s['id']}_i"] + [f"{s['id']}_{i}" for i in range(len(s['secs']))] + [f"{s['id']}_q{i}" for i in range(n)]
    for f in want:
        if not os.path.exists(f'{d}/{f}.mp3'): raise SystemExit(f'{d}/{f}.mp3 is missing')
    for q in (q for x in s['secs'] for q in x['qs']):
        if len(set(q['o'])) != 4 or not 0 <= q['a'] < 4: raise SystemExit(f"{p}: check the options of {q['q']!r}")
    s['notes'] = notes(s['id'], n)
    if len(s['notes']) != len(s['secs']): raise SystemExit(f'{d}/notes.txt: needs {len(s["secs"])} parts separated by --')
    S.append(s)

os.makedirs('dist', exist_ok=True); packs = []
for t in sorted({s.get('task', 1) for s in S}):
    a = [s for s in S if s.get('task', 1) == t]
    for i in range(0, len(a), 10):
        ids = [s['id'] for s in a[i:i+10]]; b = io.BytesIO()
        with zipfile.ZipFile(b, 'w', zipfile.ZIP_STORED) as z:
            for d in ids:
                for f in sorted(glob.glob(f'tests/{d}/{d}_*.mp3')):
                    z.writestr(zipfile.ZipInfo(os.path.basename(f), (2026, 1, 1, 0, 0, 0)), open(f, 'rb').read())
        h = hashlib.sha256(b.getvalue()).hexdigest(); n = f't{t}-{i//10+1:02d}-{h[:10]}.zip'
        open('dist/' + n, 'wb').write(b.getvalue())
        packs.append(dict(f=n, task=t, a=i + 1, b=i + len(ids), size=len(b.getvalue()), sha=h, ids=ids))
keep = {p['f'] for p in packs}
for f in glob.glob('dist/*.zip'):
    if os.path.basename(f) not in keep: os.remove(f)
j = json.dumps(dict(v=int(time.time()), sets=S, packs=packs), ensure_ascii=False, separators=(',', ':'))
open('assets/data.js', 'w', encoding='utf-8').write('const BUNDLED=' + j + ';\n'); open('dist/data.json', 'w', encoding='utf-8').write(j)
print(len(S), 'tests', len(packs), 'packs', round(sum(p['size'] for p in packs) / 1e6, 1), 'MB')
