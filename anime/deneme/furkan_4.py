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
S=[('ksd1b', 0.55, 4.45, 1, (1.0, 0.5, 0.5), -19, [(0.25, 3.75, '“Vallahi,\nMekke’den çıkmam.”', 'k')], 'Ümeyye bin Halef'),
 ('KART', 0, 1.9, 1, (1.0, 0.5, 0.5), None, [], None),
 ('gg06', 0, 3.3, 1, (1.0, 0.5, 0.5), None, [(0.3, 1.25, 'Bu adam,', 'a'), (1.45, 3.2, 'Ümeyye bin Halef.', 'a')], None),
 ('fg01', 0.2, 2.8, 1, (1.0, 0.5, 0.5), None, [(0.1, 2.5, 'Bilâl’in (r.a.)', 'a')], None),
 ('fg04', 0.3, 2.9, 1, (1.0, 0.5, 0.5), None, [(0.15, 2.3, 'göğsüne kaya\nkoyduran adam.', 'a')], None),
 ('ksb2', 0.1, 6.0, 1, (1.0, 0.5, 0.5), -34, [(0.15, 4.05, 'Medineli dostu\nSa’d bin Muâz (r.a.)', 'a'), (4.15, 5.7, 'ona bir haber vermişti.', 'a')], None),
 ('ksb3', 0, 4.0, 0.62, (1.0, 0.5, 0.5), None, [(0.45, 3.7, 'Allah Resûlü (s.a.v.),', 'a'), (3.95, 6.25, 'Ümeyye’nin öldürüleceğini\nsöylemişti.', 'a')], None),
 ('ksb2', 3.9, 6.4, 0.8, (1.45, 0.8, 0.22), -34, [(0.15, 1.85, 'Ümeyye\niman etmiyordu.', 'a'), (2.15, 3.05, 'Ama korktu.', 'a')], None),
 ('ksd1k', 0, 4.35, 0.9, (1.0, 0.5, 0.5), -36, [(0.6, 1.75, '“Vallahi” dedi,', 'a'), (2.0, 3.5, '“Muhammed (s.a.v.)\nkonuştu mu', 'a'), (3.55, 4.75, 'yalan söylemez.”', 'a')], None),
 ('kk12h', 0.3, 2.8, 1, (1.0, 0.5, 0.5), None, [(0.1, 2.4, 'Ordu toplanınca', 'a')], None),
 ('ksd2', 0.2, 5.1, 1, (1.0, 0.5, 0.5), -19, [(0, 0.78, 'Ebû Cehil\nkapısına geldi.', 'a'), (0.84, 2.2, '“Ebû Safvân!', 'k'), (3.0, 4.85, 'Sen bu vadinin\nefendisisin.”', 'k')], 'Ebû Cehil'),
 ('kcehil1', 0.45, 5.05, 1, (1.0, 0.5, 0.5), -19, [(0.1, 2.3, '“Geride kaldığını\ngörürlerse,', 'k'), (2.75, 4.55, 'herkes geride kalır.”', 'k')], None),
 ('ksd5', 0.15, 6.1, 1, (1.0, 0.5, 0.5), -18, [(0.2, 1.85, '“Madem\nbeni zorladın,', 'k'), (1.9, 5.5, 'vallahi Mekke’nin\nen iyi devesini alacağım!”', 'k')], None),
 ('ksd6', 0, 4.45, 1, (1.0, 0.5, 0.5), -33, [(0.1, 2.3, 'Deveyi savaşmak\niçin değil,', 'a'), (2.3, 4.35, 'kaçmak için almıştı.', 'a')], None),
 ('ksd7', 0.7, 4.35, 1, (1.12, 0.42, 0.42), -19, [(0.9, 3.5, '“Medineli kardeşinin\nsözünü unuttun mu?”', 'k')], None),
 ('ksd8', 0.6, 5.15, 1, (1.0, 0.5, 0.5), -19, [(0.5, 1.45, '“Unutmadım.', 'k'), (1.5, 4.45, 'Onlarla biraz gidip\ndöneceğim.”', 'k')], None),
 ('kkn1', 0, 6.4, 0.9, (1.0, 0.5, 0.5), -36, [(0.3, 3.5, 'Her konakta devesini\nyanı başına bağladı.', 'a'), (4.4, 6.3, 'Bedir’e kadar\ndönemedi.', 'a')], None),
 ('ksy2', 0, 5.1, 0.93, (1.0, 0.5, 0.5), -34, [(0.2, 1.75, 'Medine yolunda ise', 'a'), (1.9, 3.05, 'iki Müslüman,', 'a'), (3.15, 5.2, 'Mekkelilere yakalanmıştı.', 'a')], None),
 ('SON', 0, 3.9, 1, (1.0, 0.5, 0.5), None, [], None)]
def yazi(m,tur,yol,et=None):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(im); gd=ImageDraw.Draw(g); f=F('Lora_600SemiBold.ttf',62); y=1430
    renk=(255,255,255,255) if tur=='k' else (247,226,178,255)
    if et:
        fe=F('Lora_500Medium_Italic.ttf',42); w=fe.getlength(et); gd.text(((1080-w)/2,y-66),et,font=fe,fill=(0,0,0,255),stroke_width=5,stroke_fill=(0,0,0,255)); d.text(((1080-w)/2,y-66),et,font=fe,fill=(232,180,96,255))
    for s in m.split('\n'):
        w=f.getlength(s); gd.text(((1080-w)/2,y),s,font=f,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); d.text(((1080-w)/2,y),s,font=f,fill=renk); y+=80
    Image.alpha_composite(g.filter(ImageFilter.GaussianBlur(7)),im).save(yol)

import sys; sys.path.insert(0,'/home/claude/uretim-hatti')
from kurgu import ALTIN,KREM,F_KLASIK,yazi as yz,_golgeli
def kartlar():
    r=np.random.default_rng(4); z=Image.fromarray((r.random((60,34))*255).astype('uint8')).resize((1080,1920),Image.BICUBIC).filter(ImageFilter.GaussianBlur(60)); z=np.asarray(z).astype(np.float32)/255; z=(z-z.min())/(z.max()-z.min())
    ust=np.linspace(.35,1,1920)[:,None]; zem=Image.fromarray((z[...,None]*ust[...,None]*np.array([20,46,78],np.float32)+np.array([4,7,14],np.float32)).clip(0,255).astype('uint8'))
    for ad in('KART','SON'):
        im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); t=lambda y,m,b,c:d.text((540,y),m,font=yz(F_KLASIK,b),fill=c,anchor='mm')
        t(820,'\u2009'.join('FURKAN'),150,ALTIN)
        if ad=='KART': t(985,'4. Bölüm · En İyi Deve',68,KREM)
        else: t(985,'Sıradaki bölüm',44,KREM); t(1065,'5. Bölüm · Verilen Söz',72,KREM); d.line((420,1170,660,1170),fill=ALTIN,width=2); t(1260,'Devamı için takip et',60,ALTIN); t(1345,'Zâviye',50,KREM); t(1560,'Kaynak: Buhârî · Müslim · İbn Hişâm',34,KREM)
        Image.alpha_composite(zem.convert('RGBA'),_golgeli(im)).convert('RGB').save(ad+'.png')
kartlar()
SK='/tmp/sk/';SABIT={'ksd1b','ksd5','ksd8','ksd2','kcehil1'}
def oda(x):
    r=np.random.default_rng(3); n=int(.28*SR); h=r.standard_normal(n)*np.exp(-np.arange(n)/SR*17); h=np.convolve(h,np.ones(6)/6,'same'); h[:int(.008*SR)]=0; h/=np.sqrt((h**2).sum())
    return (x+.16*np.convolve(x,h)[:len(x)]).astype(np.float32)
def kapi(y):
    # özgün klibin ortam sesi yalnız konuşma olmayan yerde
    n=int(.02*SR); e=np.array([np.sqrt((y[i:i+n]**2).mean()) for i in range(0,len(y),n)]); m=(e<e.max()*.10).astype(float); m=np.array([m[max(0,i-5):i+6].min() for i in range(len(m))]); m=np.convolve(m,np.ones(7)/7,'same'); return np.interp(np.arange(len(y)),np.arange(len(m))*n,m).astype(np.float32)
T=0;bas=[];L=[];kon=[]
for i,(k,a,b,h,(z,cx,cy),_,A,et) in enumerate(S):
    if k in('KART','SON'):
        sn=round(b*24)/24; bas.append(T); sh(['ffmpeg','-y','-v','error','-loop','1','-framerate','24','-t',str(sn),'-i',k+'.png','-vf',f"scale=1188:2112,zoompan=z='1+0.0004*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=24,fade=in:st=0:d=0.3,fade=out:st={sn-.35}:d=0.35,format=yuv420p",'-t',str(sn),'-r','24','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'p{i}.mp4']); L.append(f"file 'p{i}.mp4'"); T+=sn; continue
    s=round((b-a)/h*24)/24; bas.append(T); g=['-ss',str(a),'-t',str(b-a+.05),'-i',D+k+'.mp4']; fl=f"[0:v]{'setpts=PTS/'+str(h)+',minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if h!=1 else ''}fps=24,scale={int(1080*z)//2*2}:{int(1920*z)//2*2}:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},unsharp=5:5:0.45,setsar=1,tpad=stop_mode=clone:stop_duration=1[v0]"; n=0
    for (q,w,m,t) in A:
        yol=f'y{i}_{n}.png'; yazi(m,t,yol,et if t=='k' and n==[j for j,x in enumerate(A) if x[3]=='k'][0] else None); g+=['-loop','1','-framerate','24','-t',str(s),'-i',yol]
        fl+=f";[{n+1}:v]format=rgba,fade=in:st={q}:d=0.12:alpha=1,fade=out:st={w-.1}:d=0.1:alpha=1[t{n}];[v{n}][t{n}]overlay=0:0:format=auto[v{n+1}]"; n+=1
    son=",fade=out:st=%s:d=0.9"%(s-.9) if 0 else ''
    sh(['ffmpeg','-y','-v','error',*g,'-filter_complex',fl+f";[v{n}]format=yuv420p{son}[o]",'-map','[o]','-t',str(s),'-r','24','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',f'p{i}.mp4']); L.append(f"file 'p{i}.mp4'"); T+=s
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
I={}
for i,x in enumerate(S): I.setdefault(x[0],i)
n=lambda k:bas[I[k]]
anlat('w1',n('gg06')); anlat('w2',n('ksb2')+.05); anlat('w3',n('ksb3')+.05); anlat('w4',n('ksb3')+round(4/.62*24)/24+.02)
anlat('v2',n('kk12h')+.12); anlat('v3',n('ksd6')+.1); anlat('v4',n('kkn1')+.2); anlat('v5',n('kkn1')+4.05); anlat('w5',n('ksy2')); anlat('w6',n('SON')+.25)
def davul(g,f=62):
    t=np.arange(int(1.1*SR))/SR; x=np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*26))/26*1.6))*np.exp(-t*5.2); n=rng.standard_normal(len(t))*np.exp(-t*60); n=np.convolve(n,np.ones(30)/30,'same'); return ((x+.9*n)*db(g)).astype(np.float32)
davullar=[(n('KART')+.1,-7),(n('gg06'),-13),(n('fg01'),-11),(n('ksb3'),-15),(n('ksd1k'),-13)]+[(n('kk12h')+j*.62,-10) for j in range(4)]+[(n('ksd2'),-9),(n('ksd5'),-12),(n('ksd6'),-12),(n('kkn1'),-12),(n('kkn1')+4.0,-7),(n('ksy2'),-10),(n('SON')+.1,-8)]
for t,g in davullar: ek(davul(g),t)
# rüzgâr: süzülmüş gürültü; iç sahnede kısık, dışarıda açık
w=rng.standard_normal(N); W=np.fft.rfft(w); f=np.fft.rfftfreq(N,1/SR); W*=1/(1+(f/260)**2)*(f>70); w=np.fft.irfft(W,N); w/=w.std(); z=np.arange(N)/SR
zar=np.zeros(N)
DIS={'gg06':1,'fg01':1,'fg04':1,'ksb2':.7,'kk12h':.8,'ksd6':.8,'ksd7':.7,'ksd8':.7,'kkn1':1,'ksy2':1.1}
for i,x in enumerate(S): zar[int(bas[i]*SR):]=DIS.get(x[0],.25)
q=int(.3*SR); zar=np.convolve(np.pad(zar,q,'edge'),np.ones(q)/q,'same')[q:-q]
Y[:N]+=(w*(1+.35*np.sin(z*1.1))*zar*db(-40)).astype(np.float32)
Y=Y[:N]; Y[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
sh(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.84:level=0','-ar','48000','-ac','2','ses.wav'],input=Y.tobytes())
open('l.txt','w').write('\n'.join(L)); sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','l.txt','-i','ses.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','Furkan_4.mp4'])
print('süre',T,[round(b,2) for b in bas])
