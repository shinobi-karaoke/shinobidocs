import json,re,unicodedata,subprocess,pathlib,time
import numpy as np
BIB=pathlib.Path('bib'); SR=16000
def canciones():
    r={}
    for f in sorted(BIB.glob('*/cancion.json')):
        c=json.loads(f.read_text('utf8')); r[f.parent.name[:8]]=(f.parent,c)
    return r
def audio(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).copy()
def lineas(c):
    """lineas cantadas con inicio, tope = inicio del siguiente elemento con inicio"""
    L=c['letra']['lineas'];o=c['letra'].get('offset_ms') or 0;r=[]
    for i,e in enumerate(L):
        if e['tipo']!='linea' or e['inicio_ms'] is None: continue
        s=next((x['inicio_ms'] for x in L[i+1:] if x['inicio_ms'] is not None),None)
        r.append(dict(id=e['id'],texto=e['texto'],ini=e['inicio_ms']+o,fin=None if e['fin_ms'] is None else e['fin_ms']+o,
          tope=c['metadatos']['duracion_ms'] if s is None else s+o,pal=e.get('palabras'),parte=e.get('parte'),of=e.get('origen_fin')))
    return r
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c) or c=='\u0303')
    t=unicodedata.normalize('NFC',t); return re.sub(r"[^\w\s]",' ',t).split()
