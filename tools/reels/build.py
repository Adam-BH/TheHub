"""Voix + minutage. usage : python3 build.py <matiere> [id ...]   → work/<matiere>/<id>/{v.wav,r.json}"""
import sys,re,json,os,importlib,hashlib,numpy as np,soundfile as sf
sys.path[:0]=['scripts','.'];M=importlib.import_module(sys.argv[1]);R=M.R
from kokoro_onnx import Kokoro
k=Kokoro('kokoro.onnx','voices.bin');TK=k.tokenizer;sr=24000
def seg(p):
    if p=='^A':return 'ˈeɪ'
    if p[0]=='[':return TK.phonemize(p[1:-1],'fr-fr')
    return TK.phonemize(p,'en-us')
def ph(s):
    s=re.sub(r'\{[^|}]*\|([^}]*)\}',r'\1',s)
    r=' '.join(seg(p).strip() for p in re.split(r'(\[[^\]]+\]|\^A)',s) if p.strip())
    return re.sub(r'\s+([.,?!:;])',r'\1',r)
def words(s):
    s=s.replace('...','');out=[]
    for m in re.finditer(r'\{([^|}]*)\|([^}]*)\}([.,?!:]*)|(\S+)',s):
        if m[1] is not None: out.append([m[1].replace(' ','\u00a0')+m[3],len(m[2])+2+4*bool(m[3])])
        else: w=re.sub(r'[\[\]^]','',m[4]); out.append([w,len(w)+2+4*bool(re.search('[.,:?!]$',w))])
    return out
def trim(a):
    i=np.where(np.abs(a)>.008)[0];return a[max(0,i[0]-600):i[-1]+1500]
def voix(p):   # chaque phrase est gardée dans work/cache : corriger une phrase ne refait pas les autres
    f='work/cache/'+hashlib.md5(f'{VIT}|{p}'.encode()).hexdigest()+'.npy'
    if os.path.exists(f):return np.load(f)
    a=trim(k.create(p,voice='af_heart',speed=VIT,is_phonemes=True)[0]);os.makedirs('work/cache',exist_ok=True);np.save(f,a);return a
rng=np.random.default_rng(1);n=int(.09*sr);x=np.arange(n)/sr
tap=(np.sin(2*np.pi*620*x)*.5+np.sin(2*np.pi*1130*x)*.25+rng.normal(0,.2,n)*np.exp(-x*300))*np.exp(-x*55)*.16
only=sys.argv[2:]
VIT,PAUSE,PAUSE_LIGNE,PAUSE_SCENE=.96,.55,.95,.7   # rythme : voix, silence après une phrase, après une ligne de preuve, entre deux scènes
for id,ch,title,scs in R:
    if only and id not in only:continue
    d=f'work/{sys.argv[1]}/{id}';os.makedirs(d,exist_ok=True)
    buf=[np.zeros(int(.25*sr))];t=.25;L=[];S=[];taps=[]
    for st,items in scs:
        its=[];pend=[];sat=t
        for kind,data,say in items:
            if kind=='w':
                its.append(dict(k='w',at=t));buf.append(np.zeros(5*sr));t+=5;continue
            if kind=='q':its.append(dict(k='q',d=data,at=sat));continue
            it=dict(k=kind,d=data,at=None);its.append(it);pend.append(it)
            if say is None:continue
            p0=t
            # "..." = 1.1 s of thinking time
            parts=[p for p in say.split('...')];sub=[]
            for j,p in enumerate(parts):
                if j: buf.append(np.zeros(int(1.1*sr)));t+=1.1
                if p.strip(' .'):
                    a=voix(ph(p.strip()))
                    L.append(dict(s=t,e=t+len(a)/sr,w=words(p)));buf.append(a);t+=len(a)/sr
            for j,q in enumerate(pend): q['at']=p0+j*.35;taps.append(q['at'])
            pend=[];g=PAUSE_LIGNE if kind in('d','uf','fr') else PAUSE;buf.append(np.zeros(int(g*sr)));t+=g
        last=max([i['at'] for i in its if i['at'] is not None] or [sat])
        for j,q in enumerate(pend):q['at']=last+.35*(j+1)
        S.append(dict(title=st,at=sat,items=its));buf.append(np.zeros(int(PAUSE_SCENE*sr)));t+=PAUSE_SCENE
    buf.append(np.zeros(int(.7*sr)));t+=.7
    v=np.concatenate(buf);v=v/np.abs(v).max()*.85
    for p in taps:
        p=int((p+.08)*sr);v[p:p+n]+=tap[:len(v[p:p+n])]
    sf.write(d+'/v.wav',np.clip(v,-1,1),sr)
    json.dump(dict(id=id,mat=M.META['matiere'],bg=M.META['bg'].get(ch[2],'#F5ECD7'),ch=ch,title=title,dur=len(v)/sr,lines=L,scenes=S),open(d+'/r.json','w'),ensure_ascii=False)
    print(id,title,round(t,1),flush=True)
