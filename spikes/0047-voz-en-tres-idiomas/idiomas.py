"""alinea la letra entera con el modelo del idioma y con el de fonemas; compara con las palabras a mano"""
import sys,json,glob,os,re,unicodedata,time,numpy as np,torch,torchaudio.functional as AF
from comun import audio,norm,SR
from transformers import Wav2Vec2ForCTC
dev='cuda'
def emis(m,x):
    x=torch.from_numpy(x);x=(x-x.mean())/torch.sqrt(x.var()+1e-7);n=len(x);T,H=30*SR,28*SR;P=[];i=0
    with torch.inference_mode():
        while True:
            f=min(i+T,n);lg=m(x[i:f][None].to(dev)).logits[0].float().cpu();u=f>=n;a=0 if i==0 else 50;b=len(lg) if u else len(lg)-50;P.append((i//320+a,lg[a:b]))
            if u:break
            i+=H
    o=torch.zeros(P[-1][0]+len(P[-1][1]),P[0][1].shape[1])
    for f,l in P:o[f:f+len(l)]=l
    return torch.log_softmax(o,-1)
def vit(lp,pals,sep):
    viv=[k for k,x in enumerate(pals) if x];obj=[]
    for j,k in enumerate(viv):
        if j and sep is not None:obj.append(sep)
        obj+=pals[k]
    et,_=AF.forced_align(lp[None],torch.tensor([obj],dtype=torch.int32),blank=0);et=et[0].numpy();tr=[];prev=0
    for q,e in enumerate(et):
        if e and e!=prev:tr.append([q,q+1])
        elif e:tr[-1][1]=q+1
        prev=e
    pr=np.exp(lp.numpy()[np.arange(len(et)),et]);pos=0;R=[None]*len(pals)
    for k in viv:
        n=len(pals[k]);R[k]=(tr[pos][0]*20,tr[pos+n-1][1]*20,float(np.mean([pr[a:b].mean() for a,b in tr[pos:pos+n]])));pos+=n+(sep is not None)
    return R
def grafemas(voc):
    def f(p):
        r=[]
        for ch in unicodedata.normalize('NFC',p.lower().replace('’',"'")):
            if ch in voc and (ch.isalpha() or ch=="'"):r.append(voc[ch]);continue
            b=unicodedata.normalize('NFD',ch)[0]
            if b in voc and b.isalpha():r.append(voc[b])
        return r
    return f
def fonemas(voc,lang):
    import espeakng_loader;from phonemizer.backend.espeak.wrapper import EspeakWrapper
    EspeakWrapper.set_library(espeakng_loader.get_library_path());EspeakWrapper.set_data_path(espeakng_loader.get_data_path()) if hasattr(EspeakWrapper,'set_data_path') else None
    from phonemizer.backend import EspeakBackend;from phonemizer.separator import Separator as S
    b=EspeakBackend({'en':'en-us','es':'es-419','pt':'pt-br'}[lang],language_switch='remove-flags',with_stress=False);c={}
    perd=[0,0]
    def f(p):
        k=re.sub(r"[^\w']",'',p.lower().replace('’',"'"))
        if not k:return[]
        if k not in c:
            ph=b.phonemize([k],separator=S(phone=' ',word='|',syllable=''),strip=True)[0].replace('|',' ').split();r=[]
            for h in ph:
                perd[1]+=1
                if h in voc:r.append(voc[h])
                else:
                    z=[voc[q] for q in h if q in voc];r+=z
                    if not z:perd[0]+=1
            c[k]=r
        return c[k]
    f.perd=perd;return f
def verdad(j):
    W=j.get('words') or[]
    return[(w['text'],w['start']*1000,w['end']*1000) for w in W if w.get('start') is not None]
def st(e):
    a=np.abs(e);return f"med {np.median(a):.0f} <=200 {np.mean(a<=200)*100:.0f}% <=300 {np.mean(a<=300)*100:.0f}% >1s {np.mean(a>1000)*100:.0f}%"
if __name__=='__main__':
    R={}
    for modo in sys.argv[1].split(','):
        for l in sys.argv[2].split(','):
            d='modelos/'+(l if modo=='idioma' else 'fon');voc=json.load(open(d+'/vocab.json',encoding='utf8'))
            m=Wav2Vec2ForCTC.from_pretrained(d).eval().to(dev);f=grafemas(voc) if modo=='idioma' else fonemas(voc,l);T=[]
            for p in sorted(glob.glob(f'idi_voz/{l}_*.flac')):
                n=os.path.basename(p)[:-5];j=json.load(open(f'idi/{l}/{n[3:]}.json',encoding='utf8'));V=verdad(j);pal=[v[0] for v in V] or j['text'].split()
                A=vit(emis(m,audio(p)),[f(w) for w in pal],voc.get('|') if modo=='idioma' else None);R[f'{modo}_{n}']=[pal,A]
                if V:
                    e=np.array([a[0]-v[1] for a,v in zip(A,V) if a]);T.append(e);print(modo,n,(j.get('genre') or '')[:12],len(e),st(e),'conf %.2f'%np.mean([a[2] for a in A if a]),flush=True)
            if T:print('==',modo,l,'todas',st(np.concatenate(T)),'| mediana por cancion %.0f'%np.median([np.median(np.abs(e)) for e in T]),'| fonemas perdidos',getattr(f,'perd',''),flush=True)
            del m;torch.cuda.empty_cache()
    json.dump(R,open(f'sal/idiomas_{sys.argv[1]}_{sys.argv[2]}.json','w',encoding='utf8'),ensure_ascii=False)
