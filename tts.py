import sys,json,subprocess,random,os
sys.path.insert(0,'.')
import importlib
MOD=sys.argv[2] if len(sys.argv)>2 else 'content'
SETS=importlib.import_module(MOD).SETS
import numpy as np, soundfile as sf
R='../tts/'; os.makedirs('assets/audio',exist_ok=True); os.makedirs('wav',exist_ok=True)
part=int(sys.argv[1]) if len(sys.argv)>1 else -1
def parse(s):
    out=[]
    for si,(t,qs) in enumerate(s['secs']):
        L=[(l[0],l[3:]) for l in t.strip().split('\n')]; assert all(a in'AB' for a,_ in L)
        Q=[]
        for qi,q in enumerate(qs):
            f=q.split('|'); assert len(f)==7,q
            ev=[i for i,l in enumerate(L) if f[5].lower() in l[1].lower()]; assert len(ev)>=1,(s['id'],f[5]); assert len(set(f[1:5]))==4,q
            Q.append((f,ev[0]))
        out.append((L,Q))
    assert sum(len(q) for _,q in out)==8
    return out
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
    sf.write(f'wav/{n}.wav',np.clip(a,-.98,.98),24000)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'wav/{n}.wav','-ac','1','-b:a','56k',f'assets/audio/{n}.mp3'],check=True); os.remove(f'wav/{n}.wav')
sil=lambda s:np.zeros(int(s*24000),'float32')
for i,(s,p) in enumerate(P):
    if i%2!=part: continue
    nar='af_bella' if s['A'][1]=='f' and s['id']!='s2' else 'am_michael'
    if nar in(s['A'],s['B']): nar='am_adam'
    rnd=random.Random(s['id']); o=dict(id=s['id'],title=s['title'],intro=s['intro'],names=[s['an'],s['bn']],secs=[])
    enc(say(s['intro'],nar,.9),s['id']+'_i'); n=0
    # balanced answer positions: two of each letter
    pos=[0,1,2,3]*2; rnd.shuffle(pos)
    for si,(L,Q) in enumerate(p):
        buf=[sil(.4)];t=.4;lines=[]
        for sp,tx in L:
            a=say(tx,s[sp]); d=len(a)/24000
            lines.append([0 if sp=='A' else 1,tx,round(t,2),round(t+d,2)]); g=rnd.uniform(.15,.45); buf+=[a,sil(g)]; t+=d+g
        enc(np.concatenate(buf),f"{s['id']}_{si}"); qs=[]
        for f,ev in Q:
            enc(say(f[0].replace('NOT','not'),nar,.9),f"{s['id']}_q{n}")
            w=f[2:5]; rnd.shuffle(w); w.insert(pos[n],f[1])
            qs.append(dict(q=f[0],o=w,a=pos[n],e=ev,x=f[6])); n+=1
        o['secs'].append(dict(dur=round(t,1),lines=lines,qs=qs))
    json.dump(o,open(f"wav/{s['id']}.json",'w'),ensure_ascii=False); print(s['id'],[x['dur'] for x in o['secs']],flush=True)
