import json,glob,re
def key(p):
    m=re.search(r'/([a-z])(\d+)\.json',p); return('hsbc'.index(m[1]),int(m[2]))
D=[json.load(open(x)) for x in sorted(glob.glob('wav/*.json'),key=key)]
open('assets/data.js','w').write('const DATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(D),'sets',{p:sum(d['id'][0]==p for d in D) for p in 'hsbc'})
