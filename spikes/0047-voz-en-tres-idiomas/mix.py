import os,torch;os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__),"lib"))
from idiomas import *
from comun import canciones,lineas
import jiwer
k='c993bf84';d,c=canciones()[k];L=lineas(c);voc=json.load(open('modelos/fon/vocab.json',encoding='utf8'));m=Wav2Vec2ForCTC.from_pretrained('modelos/fon').eval().to('cuda')
x=audio(d/'pistas/voz.opus');lp=emis(m,x);fe,fi=fonemas(voc,'es'),fonemas(voc,'en')
EN=set("the a an and or of to in on at is are was i i'm you he she it we they my your his her our me him us them this that with for not but so do don't just all can will be".split());ES=set("el la los las un una de del y o que en con por para no me te se mi tu su lo al es soy como si ya más yo tú nos le cuando sin".split())
def lengua(t):
    w=re.findall(r"[a-záéíóúüñ']+",t.lower());e=sum(q in EN for q in w);s=sum(q in ES for q in w)+len(re.findall('[ñáéíóú¿¡]',t));return 'en' if e>s else 'es'
G=[lengua(l['texto']) for l in L];print('lineas en ingles',G.count('en'),'de',len(G))
def corre(G):
    A=vit(lp,[(fi if g=='en' else fe)(w) for l,g in zip(L,G) for w in l['texto'].split()],None);q=0;R=[]
    for l in L:n=len(l['texto'].split());R.append(A[q:q+n]);q+=n
    return R
for n,g in(('todo es',['es']*len(L)),('por linea',G)):
    R=corre(g)
    for que,S in(('todas',None),('lineas en ingles','en'),('lineas en español','es')):
        e=np.array([w[0]-p['inicio_ms'] for l,a,h in zip(L,R,G) if S in(None,h) for w,p in zip(a,l['pal']) if w]);print(n,'|',que,len(e),st(e))
del m;torch.cuda.empty_cache()
from faster_whisper import WhisperModel
M=WhisperModel('modelos/faster-whisper-large-v3-turbo',device='cuda',compute_type='float16');ref=[norm(l['texto']) for l in L]
for n,a in(('es',dict(language='es')),('multi',dict(multilingual=True)),('en',dict(language='en'))):
    s,_=M.transcribe(x,beam_size=5,condition_on_previous_text=False,**a);h=[w for g in s for w in norm(g.text)];r=[w for q in ref for w in q];o=jiwer.process_words(' '.join(r),' '.join(h));ok=set(i for z in o.alignments[0] if z.type=='equal' for i in range(z.ref_start_idx,z.ref_end_idx));q=0;T={'en':[0,0],'es':[0,0]}
    for w,g in zip(ref,G):
        for _ in w:T[g][1]+=1;T[g][0]+=q in ok;q+=1
    print('letra',n,'WER %.1f'%(o.wer*100),{g:'%.0f%% bien'%(100*a/b) for g,(a,b) in T.items()})
