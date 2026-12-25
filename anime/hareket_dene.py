import sys,subprocess;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from poz import *
K='/tmp/poz/kare/omer-kare/'
def yaz(ad,n,f):
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p /tmp/poz/c/{ad}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(n):
        k=f(i); p.stdin.write(cv2.cvtColor(k,cv2.COLOR_BGR2RGB).tobytes())
        if i in SEC.get(ad,()): cv2.imwrite(f'/tmp/poz/c/{ad}{i:03d}.jpg',k)
    p.stdin.close();p.wait()
SEC={'x':(),'yuru':(0,3,6,9,12,15,18,21,60),'kilic':(0,10,19,20,21,23,26,30,36),'el':(0,14,20,26,30,40)}
# --- yürüyüş
P=panel(K+'p4.jpg'); D=[]
for c in P:
    ys,xs=np.where(c[...,3]>128); t=ys.min(); bx=xs[ys<t+150]; D.append((c,(bx.min()+bx.max())/2,ys.max(),t)); print('poz',t,ys.max(),D[-1][1])
z=cv2.imread(K+'k03b.jpg'); h,w=z.shape[:2]
y0=int(h*.80); g=cv2.cvtColor(z,cv2.COLOR_BGR2GRAY); m=np.zeros((h,w),np.uint8); m[y0:]=(cv2.GaussianBlur(g,(0,0),4)[y0:]<52)*255
m[:,:int(w*.17)]=0;m[:,int(w*.83):]=0
m=cv2.GaussianBlur(cv2.dilate(m,np.ones((25,25),np.uint8)),(0,0),8); y=np.arange(h); my=np.where(y>y0,np.maximum(0,y0-(y-y0)*.42),y).astype(np.float32)
q=cv2.remap(z,np.tile(np.arange(w,dtype=np.float32),(h,1)),np.tile(my[:,None],(1,w)).astype(np.float32),cv2.INTER_LINEAR)
r=np.clip((y-y0)/(h-y0),0,1); q=(q*(1-.55*r)[:,None,None]).astype(np.uint8); m3=cv2.merge([m]*3); z=cv2.add(cv2.multiply(q,m3,scale=1/255),cv2.multiply(z,255-m3,scale=1/255))
sira=[0,2,1,3]; bob=[0,10,-4,-14]
def yuru(i):
    p=i//3; c,cx,alt,ust=D[sira[p%4]]; ayna=(p//4)%2==1; s=.955**(p/4)
    zoom=1+.05*i/84; k=cv2.warpAffine(z,cv2.getRotationMatrix2D((w*.5,h*.6),0,W/w*zoom*1.04)+np.float32([[0,0,W/2-w*.5],[0,0,H*.6-h*.6]]),(W,H))
    boy=D[0][2]-D[0][3]; o=900/boy*s; ay=H*.62+ (H*.865-H*.62)*s   # ayak zemini ufka doğru yaklaşır
    X=W*.5+ (6 if ayna else -6)*s
    zemin=D[0][2]; M=yerlestir(cx,zemin,X,ay+bob[p%4]*s,o,0,ayna)
    # gölge: siluet yere, izleyiciye doğru uzanır
    G=np.float32([[M[0,0]*1.15,0,X-M[0,0]*1.15*cx],[0,-o*.55,ay-12*s+o*.55*zemin]]); siy=c.copy(); siy[...,:3]=(24,14,10)
    k=bas(k,siy,G,alfa=.62,yari=5); k=bas(k,c,M,(.60,.56,.57))
    return k
yaz('yuru',96,yuru)
# --- kılıç: iki hücre birbirinin içinden kayar
a=cv2.imread(K+'p5.jpg'); hw=a.shape[1]//2; A=yesil_sil(a[30:-30,30:hw-40]); B=yesil_sil(a[30:-30,hw+40:-30])
def eks(c,y1,y2):
    ys,xs=np.where(c[y1:y2,:,3]>128); return (np.percentile(xs,3)+np.percentile(xs,97))/2,np.percentile(xs,97)-np.percentile(xs,3)
ka,ga=eks(A,1500,3000); kb,gb=eks(B,2900,3600); ay_=np.where(A[...,3]>128)[0]; by=np.where(B[...,3]>128)[0]; print('kilic',ka,ga,ay_.min(),ay_.max(),'kin',kb,gb,by.min(),by.max())
_k=int(round(ka)); A[1135:1240,_k-104:_k]=A[1135:1240,_k+1:_k+105][:,::-1]; _n=170; A[1240:,_k-_n:_k]=A[1240:,_k+1:_k+1+_n][:,::-1]  # yeşilin yediği ağız: namlu simetrik
cv2.imwrite('/tmp/poz/c/A.png',cv2.resize(A,None,fx=.25,fy=.25));cv2.imwrite('/tmp/poz/c/B.png',cv2.resize(B,None,fx=.25,fy=.25))
kap=1130 # balçak altı
for c in (A,B):  # kol karanlığa karışır, kesik kenar görünmez
    n=c.shape[1]; r_=np.clip((n-120-np.arange(n))/520,0,1); c[...,3]=(c[...,3]*r_[None,:]).astype(np.uint8)
agiz=by.min()+90; olc=.80; ACI=38; tam=ay_.max()-kap+40
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); isik=np.exp(-(((xx-W*.82)/520)**2+((yy-H*.2)/760)**2)); zem=np.dstack([18+22*isik,12+52*isik,10+110*isik]).astype(np.uint8)
def kilic(i):
    j=i//2*2 if i<18 else i
    cek=.05+.10*yumusak(j/16) if j<=18 else .15+.85*(1-(1-min(1,(j-18)/9))**3)
    titre=[(0,0),(9,-7),(-6,5),(3,-2)][min(3,max(0,i-25))] if 25<=i<28 else (0,0)
    ti=.94+.06*np.sin(i*1.7)*np.sin(i*.6); k=cv2.convertScaleAbs(zem,alpha=ti)
    r=np.deg2rad(ACI); uz=cek*tam*olc; ox,oy=W*.30+titre[0],H*.70+titre[1]     # kın ağzı
    yon=(np.sin(r),-np.cos(r))
    Ac=A.copy(); gir=int(kap+cek*tam); 
    if gir<A.shape[0]: Ac[gir:,int(ka-ga*1.2):int(ka+ga*1.2)]=0
    M=yerlestir(ka,kap,ox+yon[0]*uz,oy+yon[1]*uz,olc,ACI)
    if 18<i<26:
        for q in (.45,.25): k=bas(k,Ac,yerlestir(ka,kap,ox+yon[0]*uz*(1-q*.35),oy+yon[1]*uz*(1-q*.35),olc,ACI),(.7,.8,1),alfa=.35*q+.1,yari=6)
    k=bas(k,Ac,M,(.95,.95,1.0)); k=bas(k,B,yerlestir(kb,agiz-90,ox-0,oy,olc*ga/gb*1.25,ACI),(.85,.85,.95))
    if i>=27:  # namludan geçen parıltı
        t=(i-27)/16; 
        if t<1:
            d=(1-t)*uz; px,py=ox+yon[0]*d,oy+yon[1]*d; pr=np.zeros((H//4,W//4,3),np.uint8); cv2.circle(pr,(int(px/4),int(py/4)),9,(200,240,255),-1); cv2.line(pr,(int((px-150)/4),int((py-117)/4)),(int((px+150)/4),int((py+117)/4)),(170,215,255),2,cv2.LINE_AA)
            k=cv2.add(k,cv2.resize(cv2.convertScaleAbs(cv2.GaussianBlur(pr,(0,0),6),alpha=2.6),(W,H)))
    return k
yaz('kilic',66,kilic)
# --- el gevşer: iki yakın çekim, kılıç yerinde durur
E_=panel(K+'p6.jpg')
def el(i):
    ti=.95+.05*np.sin(i*1.3); k=cv2.convertScaleAbs(zem,alpha=ti*.9)
    if i<26:
        c=E_[0 if i<14 else 1]; tt=[(0,0),(2,-1),(-2,1)][i//2%3] if i<14 else (0,0); return bas(k,c,yerlestir(650,1350,W*.42+tt[0],H*.5+tt[1],1.02),(ti,ti,ti))
    c=E_[2 if i<35 else 3]; return bas(k,c,yerlestir(700,1300,W*.47,H*.47+3*np.sin(max(0,i-38)*.25)*np.exp(-max(0,i-38)*.08),.80),(ti,ti,ti))
yaz('el',64,el)
