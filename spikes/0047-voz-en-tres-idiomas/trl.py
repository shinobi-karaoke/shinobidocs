import os,torch,json,glob;os.add_dll_directory(os.path.join(os.path.dirname(torch.__file__),"lib"))
import time,jiwer,collections,numpy as np
from comun import audio,norm
from faster_whisper import WhisperModel
m=WhisperModel('modelos/faster-whisper-large-v3-turbo',device='cuda',compute_type='float16');G=collections.defaultdict(list)
for p in sorted(glob.glob('idi_voz/*.flac')):
    n=os.path.basename(p)[:-5];l=n[:2];j=json.load(open(f'idi/{l}/{n[3:]}.json',encoding='utf8'))
    x=audio(p);d=m.detect_language(x[:30*16000*4] if len(x)>0 else x,language_detection_segments=4)
    s,_=m.transcribe(x,language=l,beam_size=5,word_timestamps=True,condition_on_previous_text=False);s=list(s)
    json.dump([[w.word,w.start,w.end] for g in s for w in g.words],open(f'sal/wl_{n}.json','w',encoding='utf8'))
    f=lambda t:norm(t.replace('’',"'").replace("'",''));o=jiwer.process_words(' '.join(f(j['text'])),' '.join(f(' '.join(g.text for g in s))));N=len(f(j['text']))
    G[l].append((o.wer*100,o.deletions/N*100,o.insertions/N*100,d[0]==l));print(n,j.get('genre'),'WER %.0f falta %.0f sobra %.0f detecta %s'%(*G[l][-1][:3],d[0]),flush=True)
for l,v in G.items():a=np.array(v,float);print('==',l,'WER medio %.1f mediana %.1f falta %.1f sobra %.1f idioma acertado %d/%d'%(a[:,0].mean(),np.median(a[:,0]),a[:,1].mean(),a[:,2].mean(),a[:,3].sum(),len(a)))
