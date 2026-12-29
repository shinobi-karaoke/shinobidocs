import sys,io,contextlib,os
from ev_c import *
def carga():
    for k,(d,c) in canciones().items():
        x=audio(d/'pistas/voz.opus');h=160;n=len(x)//h;r=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));r=np.convolve(r,np.ones(5)/5,'same')
        yield k,c,20*np.log10(r+1e-7),lineas(c),json.load(open(f'sal/w2v_{k}.json')),json.load(open(f'sal/base_{k}.json'))['voz']
def fin(db,W,tope,voz,sil,mx=300):
    a,b=int(W[0]//10),int(W[1]//10)
    if sil:  # un silencio dentro de la ultima palabra la cierra ahi
        iv=[(p,q) for p,q in voz if q>W[0] and p<W[1]]
        for (p,q),(p2,_) in zip(iv,iv[1:]):
            if p2-q>=sil and q-W[0]>=100: b=int(q//10);break
    ref=np.percentile(db[a:b+1],90)
    # si dentro de la palabra ya cayo 18 dB durante sil ms, cerrar ahi
    if sil:
        run=0;visto=False
        for t in range(a,b):
            if db[t]>ref-18: visto=True;run=0
            else:
                run+=1
                if visto and run>=sil//10: b=t-run+1;break
    j=b
    while j<min(int(tope//10),b+mx,len(db)) and db[j]>ref-18:j+=1
    return j*10
for k,c,db,L,A,voz in carga():
    print(c['metadatos']['titulo'])
    for s in (0,250,400,600):
        e=np.array([fin(db,a['ventana'][-1],l['tope'],voz,s)-l['fin'] for l,a in zip(L,A) if l['fin'] is not None and a['ventana'] and a['ventana'][-1]],float);print('  silencio',s,st(e))
        if s in(0,400) and len(L)==36 and 'Codep' in c['metadatos']['titulo']:
            for i,(l,a) in enumerate(zip(L,A)):
                f=fin(db,a['ventana'][-1],l['tope'],voz,s)-l['fin']
                if abs(f)>250: print('      linea',i+1,l['parte'],'error',f,'crudo',a['ventana'][-1][1]-l['fin'],'hueco hasta la siguiente',l['tope']-l['fin'],'conf %.2f'%a['ventana'][-1][2])
