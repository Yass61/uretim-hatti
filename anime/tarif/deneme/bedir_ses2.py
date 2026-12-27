"""Bedir film sahnesi sesi 2: zikir temposu (100 vuruş/dk, bendir ve sözsüz nefes), çekimlerin kendi sesi, earshot, tek anlatıcı.
Okun çıktığı andan âyet mealinin sonuna kadar fon susar."""
import json,subprocess,numpy as np
SR=48000; K='/tmp/sv/'; D='/home/claude/uretim-hatti/anime/efekt/k/'; Zl=json.load(open(K+'zaman3.json')); Z={a[0]:a for a in Zl}; T=lambda a:Z[a][1]; TOP=Zl[-1][1]+Zl[-1][2]; N=int(TOP*SR)
B=lambda: np.zeros((N,2),np.float32)
def oku(y,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',y,'-af',af+',aresample=48000','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def koy(M,a,t,g=1,sure=None,gir=.0,cik=.04,pan=0):
    if sure: n=int(sure*SR); a=np.concatenate([a]*(n//len(a)+1))[:n]
    n=len(a); e=np.ones(n,np.float32); k=min(n,int(gir*SR)); e[:k]*=np.linspace(0,1,k); k=min(n,int(cik*SR)); e[n-k:]*=np.linspace(1,0,k)
    a=a*e[:,None]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=max(0,int(t*SR)); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
S=B(); ef=lambda ad,t,g=1,hiz=1.0,**k: koy(S,oku(D+ad+'.ogg',f'aresample=48000,asetrate={int(48000*hiz)}'),t,g,**k)
HED=dict(g10=-34,g01=-33,g02=-32,g03=-27,fv5=-30,g06=-21,g09=-33,g13=-24,g30=-26,g31=-22,g32=-16,g17=-18,g16=-18,fv12=-17,g18=-19,g19=-20,g22=-36)
for ad,t,s,vid,vb,vs in Zl:                                 # çekimin kendi sesi; yavaşlatılan çekimde ses de uzar
    if not vid: continue
    kl=vid[:-4]; a=oku(K+vid)
    if not len(a): print('sessiz',kl); continue
    a=a[int(vb*SR):int(vs*SR)]; r=20*np.log10(np.sqrt((a**2).mean())+1e-6); h=(vs-vb)/s
    if h<.97: open(K+'_g.raw','wb').write(a.tobytes()); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i',K+'_g.raw','-af',f'atempo={max(.5,h):.4f}','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    koy(S,a[:int((s+.1)*SR)],t,min(8,10**((HED[kl]-r)/20)),gir=.04,cik=.12)
ef('ruzgar_acik',0,.8,sure=T('dovus')+1,gir=1.2,cik=.6); ef('kilic_cek',T('kilic')+.9,.8)
d=T('dovus'); ef('kalkan',d+1.0,.8); ef('gume',d+1.0,.55); ef('kilic1',d+2.35,.6,.95); ef('kilic2',d+4.35,.5,.92); ef('kilic1',d+5.0,.6,.88)
ef('gum',T('dusen')+.05,.6); ef('ruzgar_acik',T('dusen'),.7,sure=T('bekle')-T('dusen')+1,gir=.6,cik=.8)
A_=T('atli'); b=T('bekle'); r=T('birak')+1.62; o=T('ok'); c=T('carp')
ef('gumbur',b+1,.55,sure=A_+2.4-b-1,gir=4,cik=.1); ef('deri',T('birak')+.2,.35,sure=1.2)
ef('ok',r-.05,.8,sure=.5,cik=.3); ef('savur2',r,1.0); ef('savur',r+.03,.8)
ef('hava',c-2.5,1.0); ef('ruzgar_acik',r+.3,.6,sure=c-r-.4,gir=1.0,cik=.1); S[int((c-.12)*SR):int(c*SR)]*=.05
ef('gume',c,1.3); ef('patlama',c,1.3); ef('gok',c+.1,.75,sure=6,cik=2); ef('gum_genis',c-.45,.7)
h=T('hucum'); z=T('icinde'); A_=T('atli')
for hz,g,p,q in ((1.25,.5,-.3,0),(1.42,.38,.35,.09)): ef('trot',h+q,g,hz,sure=T('kusbakisi')+1.6-h-q,cik=.05,pan=p)
ef('kisneme',A_+.6,.3); [ef('trot',A_+q,g,hz,sure=2.45-q,cik=.08) for hz,g,q in ((1.3,.6,0),(1.1,.5,.13))]; k=T('kusbakisi')+1.62; ef('gume',k,1.1); ef('patlama',k,1.0)
for q,ad,g in ((3.9,'savur',.8),(4.3,'kisneme',.25)): ef(ad,z+q,g)
ef('ruzgar_acik',T('hezimet')+2,.9,sure=TOP-T('hezimet')-2,gir=2.5,cik=1.6)
# zikir temposu
M=B(); z1=oku(K+'z1.mp3','loudnorm=I=-16:TP=-2'); z2=oku(K+'z2.mp3','loudnorm=I=-16:TP=-2'); P=.5988
bir=z1[int(.51*SR):int((.51+32*P)*SR)]; iki=z2[int(6.12*SR):int((6.12+32*P)*SR)]
def hizla(a,f): open(K+'_g.raw','wb').write(a.tobytes()); return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i',K+'_g.raw','-af',f'atempo={f}','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
u=T('uckisi'); koy(M,bir,u,.34,sure=T('durus')-u,gir=3.0,cik=.5)
koy(M,bir,d+1.0,.42,sure=T('dusen')-d-1.0,gir=.3,cik=.15)
koy(M,iki,b+.2,.55,sure=T('birak')-b-.2,gir=3.5,cik=.03)            # yay gerilirken nefesli zikir yükselir, ok çıkmadan kesilir
f=1.2; hb,hi=hizla(bir,f),hizla(iki,f); L=T('hezimet')-h
koy(M,hb,h,.85,sure=L+3.5,cik=3.4); koy(M,hi,h,.75,sure=L+3.5,cik=3.4)
koy(M,iki,T('zulfikar')+.2,.20,sure=T('son')-T('zulfikar')+2,gir=2,cik=2.5)
# anlatıcı
V=B()
for n,ad,q in ((1,'karsi',.8),(2,'utbe',.25),(3,'uckisi',.1),(4,'dusen',.8),(5,'donus',2.75),(6,'bekle',.25),(7,'ok',.2),(8,'ok',4.05),(9,'hezimet',.3),(10,'hezimet',4.6),(11,'zulfikar',.7),(12,'son',.9)): koy(V,oku(K+f'ss{n}.wav'),T(ad)+q)
koy(V,oku(K+'nn4.wav'),T('durus')+.6)
g=np.abs(V).max(1); g=np.convolve((g[::48]>.01).astype(np.float32),np.ones(260)/260,'same'); g=np.clip(g*3,0,1); duck=1-.55*np.interp(np.arange(N),np.arange(len(g))*48,g).astype(np.float32)
Y=np.tanh((S*.9+M)*duck[:,None]*1.15)*.86+V; Y=np.clip(np.tanh(Y*1.05),-.95,.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14.5:TP=-2:LRA=14,alimiter=limit=0.75:level=false','-ar','48000',K+'ses3.wav'],input=Y.astype(np.float32).tobytes(),check=True)
for nm,A in (('efekt',S),('fon',M),('ses',V)): q=np.sqrt((A**2).mean(1)); print(nm,[round(float(20*np.log10(q[i*SR*2:(i+1)*SR*2].mean()+1e-6))) for i in range(int(TOP/2))])
