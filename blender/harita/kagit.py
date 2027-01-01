import numpy as np,cv2,sys,subprocess
from scipy import ndimage as nd
from PIL import Image,ImageDraw,ImageFont
from yol import *
G,Y=1080,1920;LAU,LAA=25.95,21.02
import os;B_=os.path.dirname(os.path.abspath(__file__));z=np.load(B_+'/arazi.npz');LA0,LA1,LO0,LO1,R=z['b'];h=z['h'].astype('f4');kara=z['kara'].astype('f4');den=z['den'].astype('f4')
pp=(LAU-LAA)/Y;k=np.cos(np.radians(23.6));LOO=37.30
PAY=60
gx,gy=np.meshgrid(np.arange(-PAY,G+PAY),np.arange(-PAY,Y+PAY))
mx=((LOO+gx*pp/k-LO0)/R).astype('f4');my=((LA1-(LAU-gy*pp))/R).astype('f4')
al=lambda a:cv2.remap(a.astype('f4'),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
hh=al(nd.gaussian_filter(h,2.2));km=nd.gaussian_filter(al(nd.gaussian_filter(kara,.8)),1.2);dd=al(nd.gaussian_filter(den,2))
def px(lo,la):return ((lo-LOO)*k/pp,(LAU-la)/pp)
rng=np.random.default_rng(3);sh=hh.shape
def doku(s):
    n=rng.standard_normal(sh);a=nd.gaussian_filter(n,.7)*.9+nd.gaussian_filter(n,(1,7))*1.8+nd.gaussian_filter(rng.standard_normal(sh),(9,2))*2.2+nd.gaussian_filter(rng.standard_normal(sh),40)*14
    return (a*s)[...,None]
E_=[None,90,260,480,720,980,1300]
R_=[(232,217,180),(222,196,148),(208,172,120),(188,145,97),(166,120,80),(146,101,68),(122,82,56)]
def kes(f):return np.clip(f/1.2+.5,0,1)
KAT=[]
for i,(e,c) in enumerate(zip(E_,R_)):
    if e is None:m=kes((km-.5)*14)
    else:
        f=nd.gaussian_filter(hh,2.5)-e;g=np.hypot(*np.gradient(f))+.25;m=kes(f/g)*(km>.5)
        m=nd.gaussian_filter(m,.8)
    if i: # küçük kırpıntıları at
        L,n=nd.label(m>.5);s=nd.sum(m>.5,L,range(n+1));m=m*(nd.grey_dilation((s>500)[L]&(L>0),3))
    kenar=np.clip(m-nd.shift(m,(2.2,2.2),order=1),0,1)[...,None]
    r=np.array(c,float)+doku(2.3);r=r*(1-kenar*.0)+kenar*38
    KAT.append((m.astype('f4'),r.astype('f4')))
den_=np.array((150,186,190),float)+doku(2.3)
dal=(np.abs(((dd+nd.gaussian_filter(rng.standard_normal(sh),30)*60)/9)%1-.5)<.055)&(dd>3)
den_-=(nd.gaussian_filter(dal.astype(float),.7)*20*np.clip(1-dd/110,0,1))[...,None]
den_=den_.astype('f4')
FD=os.environ.get('LORA','/usr/share/fonts/truetype/google-fonts')
F=lambda s,b=600,i=False:(lambda f:(f.set_variation_by_axes([b]),f)[1])(ImageFont.truetype(FD+'/Lora-%sVariable.ttf'%('Italic-' if i else ''),s))
def kaydir(a,dx,dy):return cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE)
def yum(x):x=min(1,max(0,x));return 1-(1-x)**3
def golge(t,m,ofs,bl,g):
    s=cv2.GaussianBlur(kaydir(m,ofs,ofs*1.25),(0,0),bl);return t*(1-g*s[...,None])
def zemin(t):
    b=den_.copy()
    for i,(m,r) in enumerate(KAT):
        a=yum((t-.05-i*.13)/.5) if t<2 else 1
        if a<=0:continue
        y=(1-a)*(-70);mm=kaydir(m,0,y) if a<1 else m;rr=r
        ofs=(9 if i else 12)+(1-a)*45
        b=golge(b,mm,ofs,7+(1-a)*16,.42*a)
        q=(mm*min(1,a*1.6))[...,None];b=b*(1-q)+rr*q
    return b
SAB=None
def etiket(d_im,xy,yazi,boy=40,renk=(58,44,32),zem=(250,243,226),yon=1,ust=False):
    f=F(boy);w=int(f.getlength(yazi))+36;hh_=boy+26;x,y=xy
    x0=x+30 if yon>0 else x-30-w;y0=y-hh_/2
    if ust:x0=x-w/2;y0=y-hh_-30
    return (x0,y0,w,hh_,yazi,f,renk,zem)
def ciz_etiket(b,e,op=1,rot=0):
    x0,y0,w,h_,yz,f,renk,zem=e;S=2
    im=Image.new('L',(b.shape[1],b.shape[0]),0);ImageDraw.Draw(im).rounded_rectangle((x0,y0,x0+w,y0+h_),5,fill=255)
    m=np.asarray(im,'f4')/255*op
    b=golge(b,m,7,5,.45);b=b*(1-m[...,None])+np.array(zem,'f4')*m[...,None]
    im=Image.new('L',(b.shape[1],b.shape[0]),0);ImageDraw.Draw(im).text((x0+w/2,y0+h_/2-2),yz,font=f,fill=255,anchor='mm')
    q=(np.asarray(im,'f4')/255*op)[...,None];return b*(1-q)+np.array(renk,'f4')*q
def disk(b,x,y,r,renk,op=1,ofs=6):
    yy,xx=np.ogrid[:b.shape[0],:b.shape[1]];x0,x1=int(max(0,x-r-40)),int(x+r+50);y0,y1=int(max(0,y-r-40)),int(y+r+55)
    s=b[y0:y1,x0:x1];d=np.hypot(xx[:,x0:x1]-x,yy[y0:y1]-y);m=np.clip(r-d+.5,0,1).astype('f4')*op
    s=golge(s,m,ofs,4,.5);b[y0:y1,x0:x1]=s*(1-m[...,None])+np.array(renk,'f4')*m[...,None];return b
EG={a:egri(a,1400) for a in YOL}
def yolciz(b,ad,o):
    n=int(o*1399)
    if n<2:return b
    P=np.array([px(*q) for q in EG[ad]])+PAY
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=s[n]
    im=np.zeros(b.shape[:2],np.uint8)
    for a in np.arange(0,L,30):
        u=np.linspace(a,min(a+18,L),6);pt=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
        cv2.polylines(im,[np.round(pt*16).astype(np.int32)],False,255,9,cv2.LINE_AA,4)
    m=im.astype('f4')/255;b=golge(b,m,3,2.5,.4);b=b*(1-m[...,None])+np.array(YOL[ad]['renk'],'f4')*m[...,None];return b
def bas(ad,o):
    q=EG[ad][int(o*1399)];x,y=px(*q);return x+PAY,y+PAY
SABIT=None
def kare(t):
    global SABIT
    if t>=1.6:
        if SABIT is None:SABIT=zemin(9)
        b=SABIT.copy()
    else:b=zemin(t)
    im=Image.new('L',(b.shape[1],b.shape[0]),0)
    ty=Image.new('L',(520,90),0);ImageDraw.Draw(ty).text((260,45),"Kızıldeniz",font=F(56,500,True),fill=255,anchor='mm');ty=ty.rotate(-57,expand=True,resample=3)
    im.paste(ty,(int(210-ty.width/2+PAY),int(980-ty.height/2+PAY)));q=(np.asarray(im,'f4')/255*.75*yum((t-.9)/.8))[...,None];b=b*(1-q)+np.array((62,104,112),'f4')*q
    for a in("kervan","muslim","ordu"):b=yolciz(b,a,oran(a,t))
    for i,(n,(la,lo)) in enumerate(YER.items()):
        a=yum((t-1.0-i*.15)/.4)
        if a<=0:continue
        x,y=px(lo,la);x+=PAY;y+=PAY-(1-a)*40
        v=1+.35*max(0,np.sin((t-8.9)*6)) if n=="Bedir" and t>8.9 else 1
        b=disk(b,x,y,15*v,(250,243,226),a);b=disk(b,x,y,8*v,(70,50,36),a,1)
        b=ciz_etiket(b,etiket(None,(x,y),n,44) if n!="Mekke" else etiket(None,(x,y+112),n,44,ust=True),a)
    for a in("ordu","muslim","kervan"):
        o=oran(a,t);z0=YOL[a]['z'][0][0];g=yum((t-z0+.2)/.35)
        if a=="kervan":g*=1-yum((t-8.7)/.5)
        if g<=.02:continue
        x,y=bas(a,o)
        b=disk(b,x,y,17,YOL[a]['renk'],g);b=disk(b,x,y,6,(250,243,226),g,1)
        # ordu/müslüman adı yere varırken Bedir etiketinin üstüne binmesin
        if a=="kervan":e=etiket(None,(x,y),YOL[a]['ad'],38,(255,248,236),YOL[a]['renk'],-1)
        elif a=="ordu":e=etiket(None,(x,y+26*min(1,o*1.5)),YOL[a]['ad'],38,(255,248,236),YOL[a]['renk'],1)
        else:e=etiket(None,(x,y),YOL[a]['ad'],38,(255,248,236),YOL[a]['renk'],1,ust=True)
        b=ciz_etiket(b,e,g)
    s=1.0+.055*(min(t,10)/10);cx,cy=px(38.79,23.3);M=cv2.getRotationMatrix2D((cx+PAY,cy+PAY),0,s);M[:,2]-=PAY
    b=cv2.warpAffine(b,M,(G,Y),flags=cv2.INTER_CUBIC)
    yy,xx=np.mgrid[0:Y,0:G];v=1-.20*np.clip(np.hypot((xx-G/2)/G,(yy-Y/2)/Y)-.35,0,1)
    return np.clip(b*v[...,None]*(1+.05*(0.5-xx/G-yy/Y+.5)[...,None]),0,255).astype('u1')
if __name__=="__main__":
    if sys.argv[1]=='k':
        for t in map(float,sys.argv[2:]):Image.fromarray(kare(t)).save(f'k_{t}.png')
    else:
        f=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {G}x{Y} -r {KARE} -i - -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p kagit_g.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(int(SURE*KARE)):f.stdin.write(kare(i/KARE).tobytes())
        f.stdin.close();f.wait();print('TAMAM')
