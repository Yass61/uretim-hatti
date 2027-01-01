"""En İyi Deve, 46 sn karakterli deneme sahnesi (02.01.2027). Klipler ve sesler anime-kare dalından /tmp/sd altına alınır. Klip istemleri: vidIQ minimax-h3, 192 kredi."""
import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SR=48000;D='/tmp/sd/';FP='/home/claude/uretim-hatti/fonts/'
F=lambda a,b:ImageFont.truetype(FP+a,b)
def sh(a,**k): return subprocess.run(a,check=True,**k)
def oku(f,a=0,b=None):
    x=np.frombuffer(sh(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); return x[int(a*SR):int(b*SR) if b else None]
def rms(x):
    n=int(.05*SR); e=np.sqrt(np.array([(x[i:i+n]**2).mean() for i in range(0,len(x)-n,n)])); return np.sqrt((e[e>e.max()*.18]**2).mean())
db=lambda d:10**(d/20)
# ad, klip, bas, bit, hız, yakınlaştırma(z,cx,cy), ses düzeyi (konuşma RMS dB) , altyazılar[(bas,bit,metin,tur)], etiket
S=[("ksd1b",.55,4.45,1,(1.0,.5,.5),-19,[(.25,3.75,"“Vallahi,\nMekke’den çıkmam.”",'k')],"Ümeyye bin Halef"),
("kk11h",0,4.35,1,(1.0,.5,.5),None,[(.15,2.0,"Medineli dostu,",'a'),(2.0,4.3,"öldürüleceğini\nhaber vermişti.",'a')],None),
("kk12h",.3,2.8,1,(1.0,.5,.5),None,[(.1,2.4,"Ordu toplanınca",'a')],None),
("ksd2",.2,5.1,1,(1.0,.5,.5),-19,[(0,.78,"Ebû Cehil\nkapısına geldi.",'a'),(.84,2.2,"“Ebû Safvân!",'k'),(3.0,4.85,"Sen bu vadinin\nefendisisin.”",'k')],"Ebû Cehil"),
("kcehil1",.45,5.05,1,(1.0,.5,.5),-19,[(.1,2.3,"“Geride kaldığını\ngörürlerse,",'k'),(2.75,4.55,"herkes geride kalır.”",'k')],None),
("ksd5",.15,6.1,1,(1.0,.5,.5),-18,[(.2,1.85,"“Madem\nbeni zorladın,",'k'),(1.9,5.5,"vallahi Mekke’nin\nen iyi devesini alacağım!”",'k')],None),
("ksd6",0,4.45,1,(1.0,.5,.5),-33,[(.1,2.3,"Deveyi savaşmak\niçin değil,",'a'),(2.3,4.35,"kaçmak için almıştı.",'a')],None),
("ksd7",.7,4.35,1,(1.12,.42,.42),-19,[(.9,3.5,"“Medineli kardeşinin\nsözünü unuttun mu?”",'k')],None),
("ksd8",.6,5.15,1,(1.0,.5,.5),-19,[(.5,1.45,"“Unutmadım.",'k'),(1.5,4.45,"Onlarla biraz gidip\ndöneceğim.”",'k')],None),
("kk18h",0,4.3,.62,(1.1,.45,.5),None,[(.4,3.7,"Her konakta devesini\nyanı başına bağladı.",'a'),(4.05,6.3,"Bedir’e kadar\ndönemedi.",'a')],None)]
def yazi(m,tur,yol,et=None):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(im); gd=ImageDraw.Draw(g); f=F('Lora_600SemiBold.ttf',62); y=1430
    renk=(255,255,255,255) if tur=='k' else (247,226,178,255)
    if et:
        fe=F('Lora_500Medium_Italic.ttf',42); w=fe.getlength(et); gd.text(((1080-w)/2,y-66),et,font=fe,fill=(0,0,0,255),stroke_width=5,stroke_fill=(0,0,0,255)); d.text(((1080-w)/2,y-66),et,font=fe,fill=(232,180,96,255))
    for s in m.split('\n'):
        w=f.getlength(s); gd.text(((1080-w)/2,y),s,font=f,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); d.text(((1080-w)/2,y),s,font=f,fill=renk); y+=80
    Image.alpha_composite(g.filter(ImageFilter.GaussianBlur(7)),im).save(yol)
SK='/tmp/sk/';SABIT={'ksd1b','ksd5','ksd8','ksd2','kcehil1'}
def oda(x):
    r=np.random.default_rng(3); n=int(.28*SR); h=r.standard_normal(n)*np.exp(-np.arange(n)/SR*17); h=np.convolve(h,np.ones(6)/6,'same'); h[:int(.008*SR)]=0; h/=np.sqrt((h**2).sum())
    return (x+.16*np.convolve(x,h)[:len(x)]).astype(np.float32)
def kapi(y):
    # özgün klibin ortam sesi yalnız konuşma olmayan yerde
    n=int(.02*SR); e=np.array([np.sqrt((y[i:i+n]**2).mean()) for i in range(0,len(y),n)]); m=(e<e.max()*.10).astype(float); m=np.array([m[max(0,i-5):i+6].min() for i in range(len(m))]); m=np.convolve(m,np.ones(7)/7,'same'); return np.interp(np.arange(len(y)),np.arange(len(m))*n,m).astype(np.float32)
T=0;bas=[];L=[];kon=[]
for i,(k,a,b,h,(z,cx,cy),_,A,et) in enumerate(S):
    s=round((b-a)/h*24)/24; bas.append(T); g=['-ss',str(a),'-t',str(b-a+.05),'-i',D+k+'.mp4']; fl=f"[0:v]{'setpts=PTS/'+str(h)+',minterpolate=fps=24:mi_mode=blend,' if h!=1 else ''}fps=24,scale={int(1080*z)//2*2}:{int(1920*z)//2*2}:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},unsharp=5:5:0.45,setsar=1,tpad=stop_mode=clone:stop_duration=1[v0]"; n=0
    for (q,w,m,t) in A:
        yol=f'y{i}_{n}.png'; yazi(m,t,yol,et if t=='k' and n==[j for j,x in enumerate(A) if x[3]=='k'][0] else None); g+=['-loop','1','-framerate','24','-t',str(s),'-i',yol]
        fl+=f";[{n+1}:v]format=rgba,fade=in:st={q}:d=0.12:alpha=1,fade=out:st={w-.1}:d=0.1:alpha=1[t{n}];[v{n}][t{n}]overlay=0:0:format=auto[v{n+1}]"; n+=1
    son=",fade=out:st=%s:d=0.9"%(s-.9) if i==len(S)-1 else ''
    (lambda *a:0)(['ffmpeg','-y','-v','error',*g,'-filter_complex',fl+f";[v{n}]format=yuv420p{son}[o]",'-map','[o]','-t',str(s),'-r','24','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'p{i}.mp4']); L.append(f"file 'p{i}.mp4'"); T+=s
N=int(T*SR); Y=np.zeros(N+SR,np.float32); rng=np.random.default_rng(5)
def ek(x,t,g=1.):
    i=int(t*SR); x=x[:len(Y)-i]; Y[i:i+len(x)]+=x*g
def kenar(x,ms=25):
    n=int(ms/1000*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
for i,(k,a,b,h,_,d,_,_) in enumerate(S):
    if d is None: continue
    x=kenar(oku((SK if k in SABIT else D)+k+'.mp4',a,b)); g_=db(d)/rms(x)
    if k in SABIT and k!='ksd8': x=oda(x)
    ek(x,bas[i],g_)
    if k in SABIT: y=oku(D+k+'.mp4',a,b); ek(kenar(y*kapi(y)),bas[i],g_*.5)
def anlat(v,t): x=oku(D+v+'.mp3'); ek(x,t,db(-18.5)/rms(x))
anlat('v1',bas[1]+.12); anlat('v2',bas[2]+.12); anlat('v3',bas[6]+.1); anlat('v4',bas[9]+.4); anlat('v5',bas[9]+4.0)
def davul(g,f=62):
    t=np.arange(int(1.1*SR))/SR; x=np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*26))/26*1.6))*np.exp(-t*5.2); n=rng.standard_normal(len(t))*np.exp(-t*60); n=np.convolve(n,np.ones(30)/30,'same'); return ((x+.9*n)*db(g)).astype(np.float32)
davullar=[(bas[1],-9),(bas[1]+1.45,-15),(bas[1]+2.9,-14)]+[(bas[2]+j*.62,-10) for j in range(4)]+[(bas[3],-9),(bas[5],-12),(bas[6],-12),(bas[9],-11),(bas[9]+3.95,-7)]
for t,g in davullar: ek(davul(g),t)
# rüzgâr: süzülmüş gürültü; iç sahnede kısık, dışarıda açık
w=rng.standard_normal(N); W=np.fft.rfft(w); f=np.fft.rfftfreq(N,1/SR); W*=1/(1+(f/260)**2)*(f>70); w=np.fft.irfft(W,N); w/=w.std(); z=np.arange(N)/SR
zar=np.interp(z,[0,bas[1],bas[2],bas[3],bas[3]+.1,bas[6],bas[6]+.3,bas[9],bas[9]+.5,T-.9,T],[.2,.8,.8,.5,.25,.2,.8,.8,1.1,1.1,0]); Y[:N]+=(w*(1+.35*np.sin(z*1.1))*zar*db(-40)).astype(np.float32)
Y=Y[:N]; Y[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
sh(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.84:level=0','-ar','48000','-ac','2','ses.wav'],input=Y.tobytes())
open('l.txt','w').write('\n'.join(L)); sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','l.txt','-i','ses.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','En_Iyi_Deve_sabit_ses.mp4'])
print('süre',T,[round(b,2) for b in bas])
