import sys,json,subprocess,random,os
sys.path.insert(0,'.')
import importlib
MOD=sys.argv[2] if len(sys.argv)>2 else 'content_hard1'
M=importlib.import_module(MOD); SETS=M.SETS; TASK=getattr(M,'TASK',1)
import numpy as np, soundfile as sf
R=os.environ.get('KOKORO','../tts')+'/'; TMP=os.environ.get('TMPDIR','/tmp')
part=int(sys.argv[1]) if len(sys.argv)>1 else -1
def parse(s):
    out=[]
    for si,(t,qs) in enumerate(s['secs']):
        L=[('A',l.strip()) if TASK in(4,6) else (l[0],l[3:]) for l in t.strip().split('\n')]; assert all(a in'ABC' for a,_ in L)
        Q=[]
        for qi,q in enumerate(qs):
            f=q.split('|'); assert len(f)==7,q
            ev=[i for i,l in enumerate(L) if f[5].lower() in l[1].lower()]; assert len(ev)>=1,(s['id'],f[5]); assert len(set(f[1:5]))==4,q
            f=[x.strip() for x in f]
            why={}
            for z in(2,3,4):
                if ' ~ ' in f[z]: f[z],w=[x.strip() for x in f[z].split(' ~ ')]; why[f[z]]=w
            Q.append((f,ev[0],why))
        out.append((L,Q))
    assert sum(len(q) for _,q in out)=={1:8,2:5,3:6,4:5,5:8,6:6}[TASK]
    return out
for s in SETS:
    if 'people' in s:  # three speakers
        for k,(n,v) in zip('ABC',s['people']): s[k]=v
P=[(s,parse(s)) for s in SETS]
if part==-1:
    print('ok',[sum(len(l[1].split()) for L,_ in p for l in L) for _,p in P]); sys.exit()
import onnxruntime as rt
from kokoro_onnx import Kokoro
o=rt.SessionOptions(); o.intra_op_num_threads=1
k=Kokoro.from_session(rt.InferenceSession(R+'k32.onnx',o,providers=['CPUExecutionProvider']),R+'voices-v1.0.bin')
def say(t,v,sp=.9):
    a,_=k.create(t,voice=v,speed=sp); return a*(0.09/max(1e-6,np.sqrt(np.mean(a[abs(a)>.01]**2))))
def enc(a,n):
    t=n.split('_')[0]; os.makedirs('tests/'+t,exist_ok=True); sf.write(f'{TMP}/{n}.wav',np.clip(a,-.98,.98),24000)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{TMP}/{n}.wav','-ac','1','-b:a','40k',f'tests/{t}/{n}.mp3'],check=True); os.remove(f'{TMP}/{n}.wav')
sil=lambda s:np.zeros(int(s*24000),'float32')
for i,(s,p) in enumerate(P):
    if i%2!=part: continue
    if os.environ.get('ONLY') and s['id'] not in os.environ['ONLY'].split(','): continue
    nar='af_bella' if s['A'][1]=='f' else 'am_michael'
    if nar in(s['A'],s['B'],s.get('C')): nar=next(v for v in('am_adam','am_michael','af_nova','am_liam') if v not in(s['A'],s['B'],s.get('C')))
    rnd=random.Random(s['id']); o=dict(id=s['id'],task=TASK,hard=1,title=s['title'],intro=s['intro'],who=['M' if s[k][1]=='m' else 'W' for k in 'ABC' if s.get(k)],names=[n for n,_ in s['people']] if 'people' in s else [s['an']]+([s['bn']] if s.get('bn') else []),secs=[])
    os.makedirs('tests/'+s['id'],exist_ok=True); enc(say(s['intro'],nar,.9),s['id']+'_i'); n=0
    # balanced answer positions: two of each letter
    pos=[0,1,2,3]*2; rnd.shuffle(pos)
    for si,(L,Q) in enumerate(p):
        buf=[sil(.4)];t=.4;lines=[]
        for sp,tx in L:
            a=say(tx,s[sp],.93 if TASK in(4,6) else 1.0); d=len(a)/24000
            lines.append(['ABC'.index(sp),tx,round(t,2),round(t+d,2)]); g=rnd.uniform(.25,.5) if TASK in(4,6) else rnd.uniform(.05,.3); buf+=[a,sil(g)]; t+=d+g
        enc(np.concatenate(buf),f"{s['id']}_{si}"); qs=[]
        for f,ev,why in Q:
            if TASK<4: enc(say(f[0].replace('NOT','not'),nar,.9),f"{s['id']}_q{n}")
            w=f[2:5]; rnd.shuffle(w); w.insert(pos[n],f[1])
            qs.append(dict(q=f[0],o=w,a=pos[n],e=ev,x=f[6],**({'w':[why.get(z,'') for z in w]} if why else {}))); n+=1
        o['secs'].append(dict(dur=round(t,1),lines=lines,qs=qs))
    if s.get('notes'): open(f"tests/{s['id']}/notes.txt",'w').write(s['notes'].strip()+'\n')
    json.dump(o,open(f"tests/{s['id']}/test.json",'w'),ensure_ascii=False,indent=1); print(s['id'],[x['dur'] for x in o['secs']],flush=True)
