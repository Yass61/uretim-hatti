import h5py,json,numpy as np
from scipy import ndimage as nd
from shapely.geometry import shape,box
from PIL import Image,ImageDraw
LA0,LA1,LO0,LO1=20.4,26.4,36.6,41.4; R=0.005
H=int((LA1-LA0)/R);W=int((LO1-LO0)/R)
A=h5py.File('/tmp/oi/pv/pvlib/data/Altitude.h5')['Altitude']
i0=int((90-LA1)*12)-4;i1=int((90-LA0)*12)+4;j0=int((LO0+180)*12)-4;j1=int((LO1+180)*12)+4
c=np.clip(A[i0:i1,j0:j1].astype(float)*28-450,0,None)
la=LA1-(np.arange(H)+.5)*R;lo=LO0+(np.arange(W)+.5)*R
yy=(90-la)*12-i0-.5;xx=(lo+180)*12-j0-.5
Y,X=np.meshgrid(yy,xx,indexing='ij')
k=np.clip(nd.map_coordinates(c,[Y,X],order=3),0,None)
g=json.load(open('/tmp/oi/t.bin'));B=box(LO0-1,LA0-1,LO1+1,LA1+1)
im=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(im)
def cz(p):
    f=lambda r:[((x-LO0)/R*2,(LA1-y)/R*2) for x,y,*_ in r.coords]
    d.polygon(f(p.exterior),fill=255)
    for q in p.interiors:d.polygon(f(q),fill=0)
for ft in g['features']:
    s=shape(ft['geometry'])
    if not s.intersects(B):continue
    s=s.buffer(0).intersection(B)
    for p in (s.geoms if hasattr(s,'geoms') else [s]):
        if p.geom_type=='Polygon':cz(p)
m=np.asarray(im.resize((W,H),Image.BOX)).astype(float)/255;kara=m>.5
rng=np.random.default_rng(7)
def gur(s):
    z=rng.standard_normal((int(H/s)+8,int(W/s)+8));y=np.arange(H)/s+3;x=np.arange(W)/s+3
    return lambda dy,dx:nd.map_coordinates(z,[np.meshgrid(y,x,indexing='ij')[0]+dy/s,np.meshgrid(y,x,indexing='ij')[1]+dx/s],order=3,mode='reflect')
w1,w2=gur(60)(0,0)*4,gur(60)(0,0)*4
r=np.zeros((H,W));amp=1;w=np.ones((H,W))
for s in(46,24,12,6.5,3.6):
    n=gur(s)(w1,w2)
    r+=amp*n*w;amp*=.52
r=(r-r.mean())/r.std()
egim=nd.gaussian_filter(nd.generic_gradient_magnitude(k,nd.sobel),14)
yer=np.clip(egim/np.percentile(egim[kara],85),.06,1.25)
uz=nd.distance_transform_edt(kara)*R*111
h=k+r*330*yer
h=np.where(kara,np.clip(h,8,None)*np.clip(uz/22,0.02,1)**.8+6,0)

from numba import njit
import heapq
@njit
def asin(h,kara,K,yuk,n):
    H,W=h.shape;N=H*W;f=h.copy().ravel();kr=kara.ravel();Y=yuk.ravel()
    rec=np.zeros(N,np.int64);ds=np.ones(N);o=np.zeros(N,np.int64)
    for it in range(n):
        g=np.zeros(N,np.bool_);q=[(0.,0)];q.pop()
        for i in range(H):
            for j in range(W):
                z=i*W+j
                if (not kr[z]) or i==0 or j==0 or i==H-1 or j==W-1:
                    g[z]=True;rec[z]=z;heapq.heappush(q,(f[z],z))
        c=0
        while len(q)>0:
            v,z=heapq.heappop(q);o[c]=z;c+=1;i=z//W;j=z%W
            for a in(-1,0,1):
                for b in(-1,0,1):
                    y=i+a;x=j+b
                    if y<0 or x<0 or y>=H or x>=W:continue
                    u=y*W+x
                    if g[u]:continue
                    g[u]=True;rec[u]=z;ds[u]=(a*a+b*b)**.5
                    heapq.heappush(q,(max(f[u],v+1e-4),u))
        al=np.ones(N)
        for s in range(c-1,-1,-1):
            z=o[s]
            if rec[z]!=z:al[rec[z]]+=al[z]
        for s in range(c):
            z=o[s];u=rec[z]
            if u!=z:
                F=K*al[z]**.45/ds[z];f[z]=(f[z]+Y[z]+F*f[u])/(1+F)
    return f.reshape(H,W)
h0=h.copy();h+=rng.standard_normal(h.shape)*8*kara
for _ in range(10):
    h=asin(h,kara,.022,np.zeros_like(h)+6*yer,4);h=np.where(kara,nd.gaussian_filter(h,.45),0)
    h+=np.where(kara,nd.gaussian_filter(h0-h,16)*.7,0);h=np.where(kara,np.clip(h,4,None),0)
den=nd.distance_transform_edt(~kara)*R*111
np.savez('/tmp/oi/harita/arazi.npz',h=h.astype('f4'),kara=kara,den=den.astype('f4'),b=np.array([LA0,LA1,LO0,LO1,R]))
for n,y,x in(('Medine',24.47,39.61),('Mekke',21.42,39.83),('Bedir',23.78,38.79),('Yenbu',24.09,38.06)):
    i,j=int((LA1-y)/R),int((x-LO0)/R);print(n,round(k[i,j]),round(h[i,j]),'kıyıya km',round(uz[i,j]))
for y in(24.0,23.78,23.4,23,22.5,22,21.6):
    i=int((LA1-y)/R);print(y,'kıyı boylamı',round(LO0+np.argmax(kara[i]&(np.arange(W)>300 if y>24.5 else True))*R,2))
gy,gx=np.gradient(h,R*111000);s=np.clip(.62+(-gx*.7+gy*.7)*3.2,0,1)
v=(s*255*kara+60*(~kara)).astype('u1');Image.fromarray(v).resize((W,H)).save('/tmp/oi/harita/golge.png')
