"""Furkan pilotunun ilk yarısı, iki okuma: a = Kapı'daki tek talimat ve düzen, b = ses kılavuzu (tür başına talimat, sessizlik haritası, bendir imzası)."""
import subprocess, sys, numpy as np
SR=48000; K='/tmp/fd/'; D='/home/claude/uretim-hatti/anime/efekt/k/'
def sh(c,i=None): return subprocess.run(c,shell=True,input=i,capture_output=True)
def oku(y,af='anull'): return np.frombuffer(sh(f'ffmpeg -v error -i {y} -af "{af},aresample=48000" -ac 1 -ar 48000 -f f32le -').stdout,np.float32).copy()
def lufs(a):
    e=sh('ffmpeg -hide_banner -f f32le -ar 48000 -ac 1 -i - -af loudnorm=print_format=summary -f null -',a.astype(np.float32).tobytes()).stderr.decode(); return float(e.split('Input Integrated:')[1].split()[0])
def soz(ad,tempo,h=-16):
    a=oku(K+ad+'.mp3',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={tempo},highpass=f=80'); a*=10**((h-lufs(a))/20)
    return np.tanh(a*1.05)/1.05
def bendir(kum=True):   # dairesel zar kipleri: gövde 180-300 Hz (telefon duyar), kısa el atağı
    n=int(2.1*SR); t=np.arange(n)/SR; r=np.random.default_rng(7); f0=112*(1+.10*np.exp(-t*28)); ph=2*np.pi*np.cumsum(f0)/SR
    b=sum(g*np.sin(ph*k+p)*np.exp(-t*d) for k,g,d,p in((1,.8,4.2,0),(1.59,.75,6,.6),(2.14,.6,8,1.1),(2.3,.4,9,2),(2.65,.3,12,.3),(3.16,.18,16,.9)))
    nz=r.standard_normal(n); F=np.fft.rfft(nz); f=np.fft.rfftfreq(n,1/SR); s=np.fft.irfft(F*np.exp(-((f-1500)/1300)**2),n); s/=abs(s).max(); b+=.35*s*np.exp(-t*85)
    b*=np.minimum(1,t/.0015); b/=abs(b).max()
    if kum:
        q=np.fft.irfft(np.fft.rfft(r.standard_normal(n))*np.exp(-((f-4200)/1900)**2),n); q/=abs(q).max(); gr=np.convolve((r.random(n)<.004)*r.random(n),np.exp(-np.arange(400)/90),'same'); gr/=gr.max()
        b+=.25*q*(.35+.65*gr)*np.clip((t-.05)/.15,0,1)*np.exp(-np.clip(t-.3,0,9)*2.6)
    return b*.7
class Miks:
    def __init__(s,ortam): s.x=np.zeros(int(75*SR)); s.o=np.zeros_like(s.x); s.g=[(0,0.)]; s.t=0; s.or_=ortam
    def koy(s,a,t,g=1): i=int(t*SR); s.x[i:i+len(a)]+=a*g
    def ortam(s,t,db,sure): son=s.g[-1][1]; s.g+=[(t,son),(t+sure,0 if db is None else 10**(db/20))]
    def bitir(s,ad):
        N=int(s.t*SR); tt=np.arange(N)/SR; e=np.interp(tt,[a for a,_ in s.g],[b for _,b in s.g]); o=np.resize(s.or_,N)*e; y=s.x[:N]+o; k=int(.6*SR); y[-k:]*=np.linspace(1,0,k)
        sh(f'ffmpeg -y -v error -f f32le -ar 48000 -ac 1 -i - -af alimiter=limit=0.89:level=0 -b:a 192k /home/claude/furkan-sayfa/{ad}.mp3',y.astype(np.float32).tobytes()); print(ad,round(s.t,1),'sn',lufs(y))
r=oku(D+'ruzgar_acik.ogg','highpass=f=150,equalizer=f=3000:t=q:w=1:g=-3'); r=r*10**((-16-lufs(np.resize(r,20*SR)))/20); k=SR; r[:k]*=np.linspace(0,1,k); r[-k:]*=np.linspace(1,0,k); r=np.concatenate([r[k//2:],r[:k//2]])
sicak=oku(D+'ruzgar_acik.ogg','highpass=f=500,lowpass=f=5000'); sicak=sicak*10**((-16-lufs(np.resize(sicak,20*SR)))/20)
tas=oku(D+'adim_agir.ogg')[:int(.6*SR)]; tas=np.interp(np.arange(0,len(tas),.7),np.arange(len(tas)),tas)*np.exp(-np.arange(len(np.arange(0,len(tas),.7)))/SR*5); tas/=abs(tas).max()
til=oku(K+'t5445.mp3'); til*=10**((-17-lufs(til))/20)
# A: Kapı düzeni
m=Miks(r); m.ortam(0,-20,.05); m.t=.3
def de(m,ad,tempo,once,sonra): a=soz(ad,tempo); m.t+=once; m.koy(a,m.t); m.t+=len(a)/SR+sonra
de(m,'a1',1.2,0,.4); m.koy(oku(D+'gum.ogg'),m.t,.8); m.t+=2.2
for i in range(2,7): de(m,f'a{i}',1.2,0,.4)
m.ortam(m.t-.3,None,.3); m.t+=.1; m.koy(til,m.t); m.t+=len(til)/SR+.4; m.ortam(m.t,-20,.4); m.t+=.3; de(m,'a7',1.2,0,1.0); m.bitir('ses-A')
# B: ses kılavuzu
m=Miks(sicak); m.ortam(0,-19,.4); m.t=0
de(m,'b1',1.10,.6,.15); m.koy(tas,m.t,.35); m.t+=1.0
m.ortam(m.t,None,.15); m.koy(bendir(),m.t+.4); m.ortam(m.t+2.1,-19,.4); m.t+=2.9
de(m,'b2',1.17,0,.4); de(m,'b3',1.17,.1,.6); m.ortam(m.t-.4,-26,.5); de(m,'b4',1.12,.3,.8); m.ortam(m.t-.6,-19,.6); de(m,'b5',1.17,0,.45); de(m,'b6',1.12,0,0)
m.ortam(m.t,None,1.0); m.t+=1.8; m.koy(til,m.t); m.t+=len(til)/SR+1.5; m.or_=np.concatenate([np.resize(sicak,int(m.t*SR)),np.resize(r,int(40*SR))]); m.ortam(m.t,-21,1.5); m.t+=.8
de(m,'b7',1.15,0,1.0); m.koy(bendir(False),m.t,.7); m.t+=2.2; m.bitir('ses-B')
