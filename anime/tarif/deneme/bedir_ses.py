"""Bedir film sahnesi sesi: çekimin kendi sesi + earshot vuruşları + davul (Lyria) + anlatıcı. Anlatıcı girince öbürleri kısılır."""
import json,subprocess,numpy as np
SR=48000; K='/tmp/sv/'; D='/home/claude/uretim-hatti/anime/efekt/k/'; Zl=json.load(open(K+'zaman2.json')); Z={a[0]:a for a in Zl}; T=lambda a:Z[a][1]; TOP=Zl[-1][1]+Zl[-1][2]; N=int(TOP*SR)
B=lambda: np.zeros((N,2),np.float32)
def oku(y,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',y,'-af',af+',aresample=48000','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def koy(M,a,t,g=1,sure=None,gir=.0,cik=.04,pan=0):
    if sure: n=int(sure*SR); a=np.concatenate([a]*(n//len(a)+1))[:n]
    n=len(a); e=np.ones(n,np.float32); k=min(n,int(gir*SR)); e[:k]*=np.linspace(0,1,k); k=min(n,int(cik*SR)); e[n-k:]*=np.linspace(1,0,k)
    a=a*e[:,None]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=int(t*SR); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
S=B()    # doğal ses + efekt
ef=lambda ad,t,g=1,hiz=1.0,**k: koy(S,oku(D+ad+'.ogg',f'aresample=48000,asetrate={int(48000*hiz)}'),t,g,**k)
G=dict(fv1=2.2,fv3=1.6,sv2k=.0,fv4=2.2,fv5=1.0,fv6=1.7,fv7=1.0,fv8=.75,fv9=2.0,fv10=.75,sv5k=1.1,fv4a=.9,sv6k=1.0,fv12=.85,fv13=1.5,fv14=2.5)
for ad,t,s,vid,vb,vs in Zl:
    if not vid: continue
    kl=vid[:-4]; g=G[kl]; a=oku(K+vid)[int(vb*SR):int(vs*SR)]
    if not g: continue
    d={'dovus1':(1.08,.17),'carpisma':(1.62,.12)}.get(ad)
    if d: i=int(d[0]*SR); a=np.concatenate([a[:i],np.zeros((int(d[1]*SR),2),np.float32),a[i:]])[:int(s*SR)]
    koy(S,a[:int((s+.08)*SR)],t,g,gir=.03,cik=.08)
ef('ruzgar_acik',0,.9,sure=T('dovus1'),gir=1.2,cik=.3)
for i in range(3): ef('kumas',T('uckisi')+.3+i*1.5,.28,cik=.2)          # yürüyüşte adım sesi yok: üç kişinin adımı tek tek tutmuyordu
ef('kilic_cek',T('kilic')-.12,.9)
ef('nefes',T('dovus1')-.42,.8,sure=1.45,cik=.02)
i=T('dovus1')+1.08; ef('kalkan',i,1.0); ef('gume',i,1.0); ef('kirilma',i,.5); ef('savur',i-.22,.8)
for q,h in ((2.58,1.05),(3.62,.95)): ef('kilic1',T('dovus1')+q+.1,.55,h)
ef('kilic2',T('gunes')+.45,.4); ef('kilic1',T('gunes')+.85,.4,1.1)
for q in (.32,1.32): ef('kilic2',T('dovus2')+q,.5,.96)
ef('savur',T('dovus2')+2.35,1.0); ef('kilic1',T('dovus2')+2.56,1.0,.9); ef('gume',T('dovus2')+2.56,.9)
ef('gum',T('dusen')+.1,.8)
ef('ruzgar_acik',T('dusen')+.6,.7,sure=T('toz')-T('dusen')-.4,gir=.8,cik=.4)
h=T('hucum1'); ef('hava',h-2.45,.9); ef('gumbur',T('toz')+.5,.6,sure=3.3,gir=2.5,cik=.03)
ef('gume',h,1.0); ef('patlama',h,.6); ef('kisneme',h+.5,.35)
c=T('carpisma')+1.62; e_=T('icinde')
for hz,g,p,o in ((1.25,.5,-.3,0),(1.42,.38,.35,.09)): ef('trot',h+o,g,hz,sure=c-h-o,cik=.03,pan=p)
S[int((c-.09)*SR):int(c*SR)]*=.08; ef('gume',c,1.2); ef('patlama',c,1.2); ef('gum_genis',c-.45,.6); ef('kilic1',c+.03,.6,.9)
for q,ad,g in ((2.5,'savur',.9),(2.95,'savur2',.7),(4.45,'kalkan',.9),(4.5,'gume',.7),(5.9,'kilic2',.5),(6.8,'kisneme',.3),(7.75,'savur',.9)): ef(ad,e_+q,g)
z=T('zulfikar'); ef('gume',z-.02,1.1); ef('patlama',z,.8); ef('ruzgar_acik',z+.6,1.0,sure=TOP-z-.6,gir=2.0,cik=1.6)
# davul
M=B(); m=oku(K+'m1.mp3'); kalp=m[int(.21*SR):int(6.637*SR)]
koy(M,kalp,T('kureys')+.1,.30,sure=T('kilic')-T('kureys')-.1,gir=3.0,cik=.05)
koy(M,kalp,i+.35,.34,sure=T('dusen')-i-.35-.35,gir=.5,cik=.04)
koy(M,m[int(10.225*SR):],h,.80,sure=z-h,cik=.03); M[int((c-.09)*SR):int(c*SR)]*=.08
# anlatıcı
V=B()
for ad,n,q in (('acilis',1,.35),('kureys',2,.5),('uckisi',3,.15),('durus',4,.7),('donus',5,.6),('zulfikar',6,1.0),('son',7,.5)): koy(V,oku(K+f'nn{n}.wav'),T(ad)+q,1.0)
g=np.abs(V).max(1); n=int(.12*SR); g=np.convolve((g[::48]>.01).astype(np.float32),np.ones(260)/260,'same'); g=np.clip(g*3,0,1); duck=1-.55*np.interp(np.arange(N),np.arange(len(g))*48,g).astype(np.float32)
Y=np.tanh((S*.85+M)*duck[:,None]*1.25)*.86+V*1.0; Y=np.clip(np.tanh(Y*1.05),-.95,.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.2:LRA=14','-ar','48000',K+'ses2.wav'],input=Y.astype(np.float32).tobytes(),check=True)
r=np.sqrt((Y**2).mean(1)); print([round(float(20*np.log10(r[k*SR:(k+1)*SR].mean()+1e-6))) for k in range(int(TOP))])
