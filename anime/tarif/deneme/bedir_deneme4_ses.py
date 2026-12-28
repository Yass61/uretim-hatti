"""Bedir savaşı deneme 4 sesi: çekimlerin kendi sesi + earshot + zikir temposu (100/dk) + tek anlatıcı. Ok çıkarken fon kesilir; hamleden sonra 1 sn mutlak sessizlik."""
import json,subprocess,numpy as np
SR=48000; K='/tmp/sv/'; D='/home/claude/uretim-hatti/anime/efekt/k/'; Zl=json.load(open(K+'zaman5.json')); Z={a[0]:a for a in Zl}; T=lambda a:Z[a][1]; TOP=Zl[-1][1]+Zl[-1][2]; N=int(TOP*SR)
B=lambda: np.zeros((N,2),np.float32)
def ff(a,af): open(K+'_g.raw','wb').write(a.astype(np.float32).tobytes()); return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i',K+'_g.raw','-af',af,'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def oku(y,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',y,'-af',af+',aresample=48000','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def koy(M,a,t,g=1,sure=None,gir=.0,cik=.04,pan=0):
    if sure: n=int(sure*SR); a=np.concatenate([a]*(n//len(a)+1))[:n]
    n=len(a); e=np.ones(n,np.float32); k=min(n,int(gir*SR)); e[:k]*=np.linspace(0,1,k); k=min(n,int(cik*SR)); e[n-k:]*=np.linspace(1,0,k)
    a=a*e[:,None]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=max(0,int(t*SR)); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
S=B(); ef=lambda ad,t,g=1,hiz=1.0,**k: koy(S,oku(D+ad+'.ogg',f'aresample=48000,asetrate={int(48000*hiz)}'),t,g,**k)
HED=dict(nal=-17,bekleyis=-27,geliyor=-18,ustumuze=-13,salvo=-24,kirildi=-18,zirhli=-24,dovus1=-21,dovus2=-19,hamle=-16)
for ad,t,s,vid,vb,vs in Zl:
    if not vid: continue
    a=oku(K+vid)
    if not len(a): print('sessiz',vid); continue
    a=a[int(vb*SR):int(vs*SR)]; r=20*np.log10(np.sqrt((a**2).mean())+1e-6); h=(vs-vb)/s
    if h<.97: a=ff(a,f'atempo={max(.5,h):.4f}')
    koy(S,a[:int((s+.05)*SR)],t,min(8,10**((HED[ad]-r)/20)),gir=.03,cik=.06)
b,y,g,u,m,sv,kr=(T(x) for x in('bekleyis','yaylar','geliyor','uc','ustumuze','salvo','kirildi'))
zu,zi,go,d1,d2,ha,ya,ka,mi=(T(x) for x in('zubeyr','zirhli','goz','dovus1','dovus2','hamle','yarik','kara','mizrak'))
# atlılar: uzaktan gelen gümbürtü sürekli büyür
ef('patlama',0,.6); ef('trot',0,.7,1.25,sure=b,cik=.05); ef('gumbur',b+.3,.75,sure=sv-b-.3,gir=8,cik=.02); ef('ruzgar_acik',b,.55,sure=y-b+2,gir=.5,cik=1.5)
for hz,gg,p,q in((1.18,.16,-.25,0),(1.36,.12,.3,.11)): ef('trot',b+2+q,gg,hz,sure=y-b-2,gir=3,cik=.3,pan=p)
for q,gg in((.4,.5),(2.6,.4)): ef('deri',y+q,gg,sure=1.6,cik=.4)
ef('gicirti',y+3.2,.35); ef('gicirti',u+.1,.6)
for t0,s0 in((g,u-g),(m,sv-m)):
    for hz,gg,p,q in((1.3,.75,-.2,0),(1.45,.6,.25,.09)): ef('trot',t0+q,gg,hz,sure=s0-q,cik=.03,pan=p)
ef('kisneme',m+.5,.35)
# salvo: her ses kesilir, sonra yaylar
S[int((sv-.02)*SR):int((sv+.10)*SR)]*=.0
for i,q in enumerate((.10,.13,.17,.22,.28)): ef('savur2',sv+q,.7,1.1-.05*i,pan=(-1)**i*.3)
ef('ok',sv+.12,1.0,sure=.7,cik=.4); ef('savur',sv+.15,.9); ef('hava',sv+.3,.9,sure=2.9,gir=.2,cik=.5); ef('ok',sv+.6,.4,.8,sure=1.8,cik=1)
for i in range(16): ef('ok',kr+.05+i*.11,.28+.1*(i%3),.9+.05*(i%5),sure=.35,cik=.2,pan=((i*7)%9-4)/9); 
ef('gume',kr+.1,.8); ef('kisneme',kr+.9,.6); ef('kisneme',kr+1.5,.4,.9,pan=.4); ef('trot',kr+1.6,.4,1.2,sure=3,gir=.3,cik=1.6); ef('gum_genis',kr,.6)
# Zübeyr (r.a.)
ef('ruzgar_acik',zu-.6,.6,sure=d1-zu+2,gir=1,cik=1); ef('kumas',zu+1.6,.35); ef('adim_cakil',zu+3.2,.35)
for q in(.7,2.4,4.2): ef('adim_agir',zi+q,.9,.85); ef('kalkan',zi+q+.05,.10,1.3)
ef('gum',zi+.1,.6); ef('nefes',go+.1,.45); ef('gum',go,.55)
k1=d2-.03; ef('savur',k1-.35,.7,.8); ef('kalkan',k1,1.2,.9); ef('gume',k1,1.0); ef('kilic2',k1+.02,.45,.8); ef('kirilma',k1+.05,.35)
ef('savur',d2+.35,.8,.8); ef('gume',d2+.72,.8); ef('kilic1',d2+.70,.35,.75); ef('adim_cakil',d2+1.5,.4); ef('nefes',d2+2.3,.5)
ef('adim_agir',ha+.55,.9); ef('savur2',ha+.8,1.0,.9); ef('gume',ha+1.0,.9); ef('hava',ha+.6,.8,sure=1.0,gir=.5,cik=.02); ef('gum',ya,.9)
S[int((ka)*SR):int((ka+.95)*SR)]=0; ef('patlama',ka-.02,.55,.7,sure=.5,cik=.45); ef('kalkan',mi+.35,.25,.8); ef('ruzgar_acik',mi,.75,sure=TOP-mi,gir=1.2,cik=1.6); ef('kumas',mi+2.5,.25)
# zikir temposu
M=B(); z1=oku(K+'z1.mp3','loudnorm=I=-16:TP=-2'); z2=oku(K+'z2.mp3','loudnorm=I=-16:TP=-2'); P=.5988
bir=z1[int(.51*SR):int((.51+32*P)*SR)]; iki=z2[int(6.12*SR):int((6.12+32*P)*SR)]
koy(M,bir,b+1.2,.40,sure=y-b-1.2,gir=3,cik=.1)
f=1.12; hb,hi=ff(bir,f'atempo={f}'),ff(iki,f'atempo={f}'); koy(M,hb,y,.75,sure=sv-y,gir=.2,cik=.01); koy(M,hi,y+1,.55,sure=sv-y-1,gir=2.5,cik=.01)
koy(M,hb,kr+.1,.62,sure=zu-kr+.6,cik=1.6)
koy(M,bir,zi,.36,sure=d1-zi,gir=1.2,cik=.05); hh=ff(bir,'atempo=1.2'); koy(M,hh,d1,.62,sure=d2+1.9-d1,cik=.35); koy(M,ff(iki,'atempo=1.2'),d1,.4,sure=d2+1.9-d1,gir=.6,cik=.35)
kal=oku(D+'gum.ogg'); [koy(M,kal,t0,.5) for t0 in(d2+2.1,d2+2.75,ha+.1)]    # hamleden önce yalnız iki-üç ağır vuruş
koy(M,iki,mi+1.5,.16,sure=TOP-mi-1.5,gir=3,cik=2)
V=B()
for n,ad,q in((1,'bekleyis',.5),(2,'yaylar',.35),(3,'zubeyr',.55),(4,'zirhli',.5),(5,'mizrak',1.0),(6,'mizrak',5.75)): koy(V,oku(K+f'sq{n}.wav'),T(ad)+q)
gg=np.abs(V).max(1); gg=np.convolve((gg[::48]>.01).astype(np.float32),np.ones(260)/260,'same'); gg=np.clip(gg*3,0,1); duck=1-.5*np.interp(np.arange(N),np.arange(len(gg))*48,gg).astype(np.float32)
Y=np.tanh((S*.95+M)*duck[:,None]*1.15)*.86+V*1.05; Y=np.clip(np.tanh(Y*1.05),-.95,.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','volume=2.6dB,alimiter=limit=0.80:level=false','-ar','48000',K+'ses5.wav'],input=Y.astype(np.float32).tobytes(),check=True)
for nm,A in(('efekt',S),('fon',M),('ses',V)): q=np.sqrt((A**2).mean(1)); print(nm,[round(float(20*np.log10(q[i*SR*2:(i+1)*SR*2].mean()+1e-6))) for i in range(int(TOP/2))])
