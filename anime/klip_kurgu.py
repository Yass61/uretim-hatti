"""Hazır kliplerden bölüm, tanıtım ve fragman kurar: altyazı, kart, anlatıcı, karakter sesi, davul, rüzgâr, ses düzeyi.

  python3 anime/klip_kurgu.py anime/tarif/<ad>.py     (klip ve ses dosyaları C['D'] klasöründe)
Tarif: S=[(klip[#etiket], bas, bit, hız, (z,cx,cy), ses dB|None, [(bas,bit,metin,tur)], konuşan)], KART={ad:[(y,metin,boy,renk)]},
SES=[(dosya, klip, kayma)], DAVUL=[(klip, kayma, dB)], DIS={klip: rüzgâr}, SABIT={sesi değişmiş klipler}. tur: a anlatıcı, k karakter, L:<kart> bilgi levhası.
"""
import os,runpy,sys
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
C=runpy.run_path(sys.argv[1]); S=C['S']; KART=C.get('KART',{}); SABIT=C.get('SABIT',set()); IC=C.get('ACIK',set()); DIS=C.get('DIS',{}); CIKTI=C['CIKTI']
os.makedirs(C['IS'],exist_ok=True); os.chdir(C['IS'])
def yazi(m,tur,yol,et=None):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(im); gd=ImageDraw.Draw(g); f=F('Lora_600SemiBold.ttf',C.get('BOY',62)); y=1430
    renk=(255,255,255,255) if tur=='k' else (247,226,178,255)
    if et:
        fe=F('Lora_500Medium_Italic.ttf',42); w=fe.getlength(et); gd.text(((1080-w)/2,y-66),et,font=fe,fill=(0,0,0,255),stroke_width=5,stroke_fill=(0,0,0,255)); d.text(((1080-w)/2,y-66),et,font=fe,fill=(232,180,96,255))
    for s in m.split('\n'):
        w=f.getlength(s); gd.text(((1080-w)/2,y),s,font=f,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); d.text(((1080-w)/2,y),s,font=f,fill=renk); y+=int(C.get('BOY',62)*1.29)
    # açık zeminde okunsun: yazının arkasında kenarı belirsiz koyu bant
    yy=np.arange(1920); alt=1430+40*(m.count('\n')+1); bant=(np.exp(-((yy-alt)/170)**2)*135).astype('uint8'); z=np.zeros((1920,1080,4),'uint8'); z[...,2]=10; z[...,3]=bant[:,None]
    Image.alpha_composite(Image.alpha_composite(Image.fromarray(z,'RGBA'),g.filter(ImageFilter.GaussianBlur(7))),im).save(yol)

import sys; sys.path.insert(0,'/home/claude/uretim-hatti')
from kurgu import ALTIN,KREM,F_KLASIK,yazi as yz,_golgeli
RENK=dict(altin=ALTIN,krem=KREM)
def kart_yazi(ad):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y,m,boy,renk in KART[ad]:
        if m=='-': d.line((420,y,660,y),fill=ALTIN,width=2)
        else: d.text((540,y),m,font=yz(F_KLASIK,boy),fill=RENK[renk],anchor='mm')
    return _golgeli(im)
def kartlar():
    r=np.random.default_rng(4); z=Image.fromarray((r.random((60,34))*255).astype('uint8')).resize((1080,1920),Image.BICUBIC).filter(ImageFilter.GaussianBlur(60)); z=np.asarray(z).astype(np.float32)/255; z=(z-z.min())/(z.max()-z.min())
    ust=np.linspace(.35,1,1920)[:,None]; zem=Image.fromarray((z[...,None]*ust[...,None]*np.array([20,46,78],np.float32)+np.array([4,7,14],np.float32)).clip(0,255).astype('uint8'))
    for ad in KART:
        if not KART[ad]: Image.new('RGB',(1080,1920)).save(ad+'.png'); continue   # boş kart: ani karartma
        Image.alpha_composite(zem.convert('RGBA'),kart_yazi(ad)).convert('RGB').save(ad+'.png')
        Image.alpha_composite(Image.new('RGBA',(1080,1920),(4,8,18,C.get('PERDE',{}).get(ad,150))),kart_yazi(ad)).save('L'+ad+'.png')
kartlar()
SK='/tmp/sk/'
def oda(x):
    r=np.random.default_rng(3); n=int(.28*SR); h=r.standard_normal(n)*np.exp(-np.arange(n)/SR*17); h=np.convolve(h,np.ones(6)/6,'same'); h[:int(.008*SR)]=0; h/=np.sqrt((h**2).sum())
    return (x+.16*np.convolve(x,h)[:len(x)]).astype(np.float32)
def kapi(y):
    # özgün klibin ortam sesi yalnız konuşma olmayan yerde
    n=int(.02*SR); e=np.array([np.sqrt((y[i:i+n]**2).mean()) for i in range(0,len(y),n)]); m=(e<e.max()*.10).astype(float); m=np.array([m[max(0,i-5):i+6].min() for i in range(len(m))]); m=np.convolve(m,np.ones(7)/7,'same'); return np.interp(np.arange(len(y)),np.arange(len(m))*n,m).astype(np.float32)
T=0;bas=[];L=[];kon=[]
for i,(k,a,b,h,(z,cx,cy),_,A,et) in enumerate(S):
    if k in KART:
        sn=round(b*24)/24; bas.append(T); sh(['ffmpeg','-y','-v','error','-loop','1','-framerate','24','-t',str(sn),'-i',k+'.png','-vf',f"scale=1188:2112,zoompan=z='1+0.0004*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=24,fade=in:st=0:d=0.3,fade=out:st={sn-.35}:d=0.35,format=yuv420p",'-t',str(sn),'-r','24','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'p{i}.mp4']); L.append(f"file 'p{i}.mp4'"); T+=sn; continue
    s=round((b-a)/h*24)/24; bas.append(T); g=['-ss',str(a),'-t',str(b-a+.05),'-i',D+k.split('#')[0]+'.mp4']; fl=f"[0:v]{'setpts=PTS/'+str(h)+',minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if h!=1 else ''}fps=24,scale={int(1080*z)//2*2}:{int(1920*z)//2*2}:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},unsharp=5:5:0.45,setsar=1,{'fade=in:st=0:d=0.16:color=white,' if k in C.get('CAK',set()) else ''}{'eq=contrast=1.08:gamma=1.16:saturation=1.08,' if C.get('SERT') else ''}tpad=stop_mode=clone:stop_duration=1[v0]"; n=0
    for (q,w,m,t) in A:
        yol=f'y{i}_{n}.png'; t.startswith('L:') and (yol:='L'+t[2:]+'.png'); t.startswith('L:') or yazi(m,t,yol,et if t=='k' and n==([j for j,x in enumerate(A) if x[3]=='k']+[0])[0] else None); g+=['-loop','1','-framerate','24','-t',str(s),'-i',yol]
        fl+=f";[{n+1}:v]format=rgba,{f'fade=in:st={q}:d=0.12:alpha=1,' if q>=0 else ''}fade=out:st={w-.1}:d=0.1:alpha=1[t{n}];[v{n}][t{n}]overlay=0:0:format=auto[v{n+1}]"; n+=1
    son=",fade=out:st=%s:d=0.9"%(s-.9) if 0 else ''
    sh(['ffmpeg','-y','-v','error',*g,'-filter_complex',fl+f";[v{n}]format=yuv420p{son}[o]",'-map','[o]','-t',str(s),'-r','24','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'p{i}.mp4']); L.append(f"file 'p{i}.mp4'"); T+=s
N=int(T*SR); Y=np.zeros(N+SR,np.float32); rng=np.random.default_rng(5)
def ek(x,t,g=1.):
    i=int(t*SR); x=x[:len(Y)-i]; Y[i:i+len(x)]+=x*g
def kenar(x,ms=25):
    n=int(ms/1000*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
for i,(k,a,b,h,_,d,_,_) in enumerate(S):
    if d is None: continue
    x=kenar(oku((SK if k in SABIT else D)+k.split('#')[0]+'.mp4',a,b)); g_=db(d)/rms(x)
    if k in SABIT and k not in IC: x=oda(x)
    ek(x,bas[i],g_)
    if k in SABIT: y=oku(D+k.split('#')[0]+'.mp4',a,b); ek(kenar(y*kapi(y)),bas[i],g_*.5)
def anlat(v,t): x=oku(D+v+'.mp3'); ek(x,t,db(-18.5)/rms(x))
I={}
for i,x in enumerate(S): I.setdefault(x[0],i)
n=lambda k:bas[I[k]]
for v,k,o in C['SES']: anlat(v,n(k)+o)
def davul(g,f=62):
    t=np.arange(int(1.1*SR))/SR; x=np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*26))/26*1.6))*np.exp(-t*5.2); n=rng.standard_normal(len(t))*np.exp(-t*60); n=np.convolve(n,np.ones(30)/30,'same'); return ((x+.9*n)*db(g)).astype(np.float32)
davullar=[(n(k)+o,g) for k,o,g in C['DAVUL']]
for t,g in davullar: ek(davul(g),t)
def efekt(ad,g,sure=2.):
    t=np.arange(int(sure*SR))/SR
    if ad=='bum':      # derin darbe: inen alt ses + kısa patlama
        x=np.sin(2*np.pi*(38*t+34*(1-np.exp(-t*9))/9))*np.exp(-t*2.1); z_=rng.standard_normal(len(t))*np.exp(-t*16); x=x+.5*np.convolve(z_,np.ones(40)/40,'same')*4
    elif ad=='yuksel': # yükselen rüzgâr; sonunda bıçak gibi kesilir
        z_=rng.standard_normal(len(t)); W_=np.fft.rfft(z_); f_=np.fft.rfftfreq(len(t),1/SR); a_=np.fft.irfft(W_*np.exp(-((f_-300)/260)**2),len(t)); b_=np.fft.irfft(W_*np.exp(-((f_-1500)/900)**2),len(t)); r=t/sure; x=(a_/a_.std()*(1-r)+b_/b_.std()*r)*r**2.2*.4; x[-int(.01*SR):]*=np.linspace(1,0,int(.01*SR))
    elif ad=='kalp':
        x=np.zeros(len(t))
        for v in np.arange(0,sure-.3,.95):
            for d_,a_ in((0,1),(.24,.65)): i=int((v+d_)*SR); q_=np.arange(min(int(.3*SR),len(t)-i))/SR; x[i:i+len(q_)]+=a_*np.sin(2*np.pi*46*q_)*np.exp(-q_*16)
    return (x*db(g)).astype(np.float32)
for k,o,ad,g,sn in C.get('EFEKT',[]): ek(efekt(ad,g,sn),n(k)+o)
for f_,a_,b_,g_,k,o in C.get('PARCA',[]): x=kenar(oku(D+f_+'.mp4',a_,b_),8); ek(x,n(k)+o,db(g_)/rms(x))   # başka klipten tek ses
# rüzgâr: süzülmüş gürültü; iç sahnede kısık, dışarıda açık
w=rng.standard_normal(N); W=np.fft.rfft(w); f=np.fft.rfftfreq(N,1/SR); W*=1/(1+(f/260)**2)*(f>70); w=np.fft.irfft(W,N); w/=w.std(); z=np.arange(N)/SR
zar=np.zeros(N)
for i,x in enumerate(S): zar[int(bas[i]*SR):]=DIS.get(x[0],.25)
q=int(.3*SR); zar=np.convolve(np.pad(zar,q,'edge'),np.ones(q)/q,'same')[q:-q]
Y[:N]+=(w*(1+.35*np.sin(z*1.1))*zar*db(-40)).astype(np.float32)
for k,o,sn in C.get('SUS',[]):                          # tam sessizlik
    i=int((n(k)+o)*SR); Y[i:i+int(sn*SR)]=0
Y=Y[:N]; Y[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
sh(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',C.get('SON_SES','')+'loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.84:level=0','-ar','48000','-ac','2','ses.wav'],input=Y.tobytes())
open('l.txt','w').write('\n'.join(L)); sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','l.txt','-i','ses.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',CIKTI])
print('süre',T,[round(b,2) for b in bas])
