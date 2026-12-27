"""Builds assets/data.js (bundled with the app) and dist/ (published on the `packs` branch).
dist/data.json lists the tests and the audio packs; each pack is a zip with the mp3s of up to 10 tests."""
import hashlib, io, json, glob, os, re, time, zipfile
def key(p):
    m = re.search(r'/([a-z])(\d+)\.json', p); return ('hbc'.index(m[1]), int(m[2]))
S = [json.load(open(x)) for x in sorted(glob.glob('wav/*.json'), key=key)]
os.makedirs('dist', exist_ok=True)
packs = []
for t in sorted({s.get('task', 1) for s in S}):
    a = [s for s in S if s.get('task', 1) == t]
    for i in range(0, len(a), 10):
        ids = [s['id'] for s in a[i:i+10]]; b = io.BytesIO()
        with zipfile.ZipFile(b, 'w', zipfile.ZIP_STORED) as z:
            for d in ids:
                for f in sorted(glob.glob(f'audio/{d}_*.mp3')):
                    z.writestr(zipfile.ZipInfo(os.path.basename(f), (2026, 1, 1, 0, 0, 0)), open(f, 'rb').read())
        h = hashlib.sha256(b.getvalue()).hexdigest(); n = f't{t}-{i//10+1:02d}-{h[:10]}.zip'
        open('dist/' + n, 'wb').write(b.getvalue())
        packs.append(dict(f=n, task=t, a=i + 1, b=i + len(ids), size=len(b.getvalue()), sha=h, ids=ids))
keep = {p['f'] for p in packs}
for f in glob.glob('dist/*.zip'):
    if os.path.basename(f) not in keep: os.remove(f)
body = dict(sets=S, packs=packs); old = {}
if os.path.exists('assets/data.js'):
    s = open('assets/data.js').read(); m = re.match(r'const BUNDLED=(.*);\s*$', s, re.S); old = json.loads(m[1]) if m else {}
v = old['v'] if {k: old.get(k) for k in body} == json.loads(json.dumps(body)) else int(time.time())
j = json.dumps(dict(v=v, **body), ensure_ascii=False, separators=(',', ':'))
open('assets/data.js', 'w').write('const BUNDLED=' + j + ';\n'); open('dist/data.json', 'w').write(j)
print(len(S), 'tests', len(packs), 'packs', round(sum(p['size'] for p in packs) / 1e6, 1), 'MB, version', v)
