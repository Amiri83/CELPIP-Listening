import json,glob,re
f=sorted(glob.glob('wav/s*.json'),key=lambda p:int(re.search(r's(\d+)',p)[1]))
D=[json.load(open(x)) for x in f]
open('assets/data.js','w').write('const DATA='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'); print(len(D),'sets')
