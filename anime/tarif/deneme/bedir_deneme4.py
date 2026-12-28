"""Bedir savaşı deneme 4 (28.12.2026): atlıların gelişi + ok, ardından Zübeyr'in (r.a.) dövüşü. Palet fa1: soğuk gölge, turuncu ters ışık."""
import sys, json, cv2, subprocess, numpy as np; sys.path.insert(0,'/home/claude/uretim-hatti/anime'); import canli
K='/tmp/sv/'; siyah=[8,8,12]
def tozlu():   # zg05: ufuktaki atlılar toz duvarının içinde kalsın (atlılar bir önceki çekimde çok yaklaşmıştı)
    v=cv2.VideoCapture(K+'zg05.mp4'); w,h=720,1280; Y,X=np.mgrid[0:h,0:w].astype(np.float32); r=np.random.default_rng(5)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-i',K+'zg05.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',K+'zg05k.mp4'],stdin=subprocess.PIPE)
    g=cv2.resize(r.random((26,30)).astype(np.float32),(w*2,h),interpolation=cv2.INTER_CUBIC); g=cv2.GaussianBlur(g,(0,0),9); g=(g-g.mean())/g.std(); i=0
    while True:
        ok,a=v.read()
        if not ok: break
        n=np.roll(g,-i*3,1)[:,:w]; m=np.exp(-((Y-(528-14*n))/52)**4)*np.clip(1.02+.10*n,0,1)*np.clip((X+60)/200,0,1); m=cv2.GaussianBlur(m,(0,0),5)[...,None]
        renk=np.array([92,140,205],np.float32)*(1+.16*n[...,None])*(1.05-.25*((Y-470)/120).clip(0,1))[...,None]
        p.stdin.write(np.clip(a*(1-m)+renk*m,0,255).astype(np.uint8).tobytes()); i+=1
    p.stdin.close(); p.wait()
def v(ad,kl,a,b,sure=None,**k): return dict(ad=ad,video=kl+'.mp4',vbas=a,vson=b,sure=sure or b-a,**k)
def s(ad,kr,sure,kam,etki=[],**k): return dict(ad=ad,kare=kr+'.jpg',sure=sure,kamera=kam,etki=etki,**k)
def el(sure,z0,z1,x0=.5,y0=.5,x1=None,y1=None,titre=.0015,hz=2.0,t=1):
    r=np.random.default_rng(t); n=max(2,int(sure*hz)); x1=x0 if x1 is None else x1; y1=y0 if y1 is None else y1
    return [[round(sure*i/n,3),z0+(z1-z0)*i/n,x0+(x1-x0)*i/n+float(r.normal(0,titre)),y0+(y1-y0)*i/n+float(r.normal(0,titre))] for i in range(n+1)]
T=lambda n=50,g=.4,h=(18,-8): dict(tur='toz',n=n,guc=g,hiz=list(h))
C=[
v('nal','fv4a',.2,1.5),
v('bekleyis','zg02',0,4,6.2),
s('yaylar','zs03',5.0,el(5,1.02,1.32,.5,.5,.62,.33,.0016,3),[T()]),
v('geliyor','zg04',0,1.5),
s('uc','zs03',1.1,el(1.1,2.5,2.62,.80,.245,titre=.003,hz=14),[T(20,.3)]),
v('ustumuze','zg04',1.5,3.0),
v('salvo','zg05k',0,3,3.4,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[0,1])]),
v('kirildi','zg06',.6,4,4.4,vurus=[dict(tur='renkten',t=3.6,sure=.8,renk=[196,128,70],ters=True)]),
s('zubeyr','zs08',6.4,el(6.4,1.95,1.25,.42,.36,.5,.5,.0012,2),[T(60,.5)],vurus=[dict(tur='renkten',sure=1.1,renk=[196,128,70])]),
v('zirhli','zg07',0,3,5.2),
s('goz','zs07y',1.5,el(1.5,3.6,4.3,.5,.215,titre=.0012,hz=8),[T(20,.3)]),
v('dovus1','zg08',.7,2.72),
v('dovus2','zg08',3.42,6.9,vurus=[dict(tur='savrul',t=0,sure=.2,yon=[-.2,1])]),
v('hamle','zg08',6.9,8.45),
s('yarik','zs07y',.42,[[0,6.5,.5,.205],[.42,9.5,.5,.205]]),
s('kara','zs10',1.0,[[0,1.0,.5,.5],[1,1.0,.5,.5]],vurus=[dict(tur='renkten',t=-.01,sure=.001,renk=siyah,ters=True)]),
s('mizrak','zs10',12.6,el(12.6,1.55,1.0,.42,.36,.5,.5,.0008,1),[T(40,.35),dict(tur='kumas',yer=[.42,.44],yari=[.2,.07],guc=.007,hiz=4)],vurus=[dict(tur='renkten',sure=1.6,renk=siyah),dict(tur='renkten',t=11.2,sure=1.3,renk=siyah,ters=True)]),
]
t=0
for c in C: c['sure']=round(c['sure']*24)/24; c['_t']=t; t+=c['sure']
json.dump([[c['ad'],c['_t'],c['sure'],c.get('video'),c.get('vbas'),c.get('vson')] for c in C],open(K+'zaman5.json','w'))
if __name__=='__main__': print(round(t,2)); tozlu(); canli.ciz({'cekimler':C},'/tmp/sv',K+'sessiz5.mp4')
