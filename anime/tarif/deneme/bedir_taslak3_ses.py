import json,subprocess,numpy as np
SR=48000; K='/tmp/sv/'; D='/home/claude/uretim-hatti/anime/efekt/k/'; Zl=json.load(open(K+'zaman4.json')); T={a:t for a,t,_ in Zl}; TOP=Zl[-1][1]+Zl[-1][2]; N=int(TOP*SR); B=lambda: np.zeros((N,2),np.float32)
def oku(y,af='anull'): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',y,'-af',af+',aresample=48000','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def koy(M,a,t,g=1,sure=None,gir=0,cik=.05,pan=0):
    if sure: n=int(sure*SR); a=np.concatenate([a]*(n//len(a)+1))[:n]
    n=len(a); e=np.ones(n,np.float32); k=min(n,int(gir*SR)); e[:k]*=np.linspace(0,1,k); k=min(n,int(cik*SR)); e[n-k:]*=np.linspace(1,0,k)
    a=a*e[:,None]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=max(0,int(t*SR)); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
S=B(); ef=lambda ad,t,g=1,hiz=1.0,af='anull',**k: koy(S,oku(D+ad+'.ogg',f'aresample=48000,asetrate={int(48000*hiz)},aresample=48000,{af}'),t,g,**k)
UZ='lowpass=f=900,aecho=0.8:0.6:180|320:0.35|0.2'; BO='lowpass=f=420'
y=T['yay']; a=T['adim']; h=T['hucum']; d=T['darbe']; q=T['sessiz']; r=y+1.15
ef('ruzgar_acik',0,1.0,sure=T['hirka'],gir=1.5,cik=.6)
for i,t in enumerate((2.2,5.8,T['baba']+3.4,T['uzak']+5.6)): ef('kumas',t,.35,cik=.2)
# kalp: babasını tanıdığı andan sonra
for i in range(9): ef('gum',T['baba']+2.2+i*(1.12-.03*i),.42+.03*i,.8,BO,sure=.7,cik=.4)
ef('nefes',T['el']+.4,.45,.9,sure=2.6,gir=.4,cik=.6); ef('deri',T['el']+2.2,.7,sure=1.2)
u=T['uzak']
for t,n,g,z in ((.7,'kilic1',.5,1),(1.6,'kalkan',.6,1),(2.5,'kilic2',.55,.95),(2.95,'kilic1',.4,1.1),(4.0,'kalkan',.6,.9),(4.7,'kilic2',.6,1),(5.4,'kilic1',.7,.9)): ef(n,u+t,g,z,UZ)
k=T['hirka']; ef('kumas',k+.1,1.0,.7,sure=1.6,cik=.8); ef('gum',k+1.5,.7,.8,BO); ef('ruzgar_acik',k,.5,sure=3.2,gir=.5,cik=1.0)
ef('deri',y+.1,.6,sure=1.0,cik=.1); ef('savur2',r,.9); ef('ok',r-.02,.7,sure=.5,cik=.2)
# tek oktan sonra yarım saniye tam sessizlik, sonra her şey birden
ef('gume',a,1.2); ef('gumbur',a,.7,sure=d-a,cik=.05); 
for z,g,p,o in ((1.2,.5,-.4,0),(1.4,.35,.4,.1),(1.0,.4,0,.2)): ef('trot',a+o,g,z,'lowpass=f=2600',sure=d-a-o,cik=.05,pan=p)
for t in np.arange(a+.1,d,.34): ef('adim_agir',t,.75,sure=.3,cik=.1)
for t in np.arange(h,d+5.2,.78): ef('nefes',t,.5,1.25,sure=.6,gir=.05,cik=.2)
for t,n,g,p in ((.9,'savur',.8,-.5),(1.9,'kilic1',.35,.5),(2.6,'savur2',.6,.4),(3.3,'kisneme',.35,-.4),(4.2,'savur',.9,.3)): ef(n,h+t,g,pan=p)
ef('kalkan',d+.02,1.2); ef('gume',d+.02,1.3); ef('kirilma',d+.05,.5)
# darbeden sonra kulak uğultusu: dünya boğuk
ef('gumbur',d+.2,.5,1,BO,sure=q-d+.6,cik=1.4); ef('trot',d+.2,.4,1.2,BO,sure=q-d-.2,cik=1.0); ef('kilic2',d+1.5,.5,1,BO); ef('kalkan',d+2.6,.5,1,BO); ef('gum',d+3.6,.6,.8,BO); 
ef('ruzgar_acik',q+1.6,.9,sure=TOP-q-1.6,gir=2.5,cik=1.6); ef('nefes',q+2.0,.4,.85,sure=2.4,gir=.4,cik=.8); ef('kumas',q+5.4,.35,cik=.3); ef('kumas',T['dokunus']+.2,.4,cik=.3)
M=B(); z1=oku(K+'z1.mp3','loudnorm=I=-16:TP=-2'); P=.5988; bir=z1[int(.51*SR):int((.51+32*P)*SR)]
koy(M,bir,h,.42,sure=d-h,gir=1.2,cik=.03)
V=B()
for n,ad,t in ((1,'saf',1.7),(2,'baba',1.3),(3,'dokunus',.9),(4,'son',.7)): koy(V,oku(K+f'tth{n}.wav'),T[ad]+t)
g=np.abs(V).max(1); g=np.convolve((g[::48]>.01).astype(np.float32),np.ones(260)/260,'same'); g=np.clip(g*3,0,1); duck=1-.5*np.interp(np.arange(N),np.arange(len(g))*48,g).astype(np.float32)
Y=np.tanh((S+M)*duck[:,None]*1.3)*.88+V*.95; Y[int((r+.45)*SR):int(a*SR)]*=.0; Y=np.clip(np.tanh(Y*1.05),-.95,.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','loudnorm=I=-15.5:TP=-2:LRA=18,alimiter=limit=0.75:level=false','-ar','48000',K+'ses4.wav'],input=Y.astype(np.float32).tobytes(),check=True)
print(round(TOP,1),'sn, anlatıcı %',round(100*float((np.abs(V).max(1)>.01).mean()))); w=np.sqrt((Y**2).mean(1)); print([round(float(20*np.log10(w[i*SR:(i+1)*SR].mean()+1e-6))) for i in range(int(TOP))])
