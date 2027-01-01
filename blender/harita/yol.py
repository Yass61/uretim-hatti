import numpy as np
from scipy.interpolate import PchipInterpolator
KARE=24;SURE=10.5
YER={"Medine":(24.47,39.61),"Bedir":(23.78,38.79),"Mekke":(21.42,39.83)}
# (boylam, enlem); yollar temsilî, yönler kaynaktaki anlatıma göre
YOL={
 "kervan":dict(ad="Kervan",renk=(196,58,40),p=[(38.35,26.0),(38.42,25.5),(38.50,25.0),(38.56,24.5),(38.66,24.12),(38.71,23.95),(38.66,23.80),(38.60,23.64),(38.70,23.42),(38.84,23.1),(38.98,22.8),(39.10,22.5),(39.14,22.15),(39.22,21.85),(39.42,21.6),(39.80,21.43)],
   z=[(0.9,0),(3.6,.395),(4.3,.40),(5.3,.50),(8.6,.985)]),
 "muslim":dict(ad="Müslümanlar",renk=(38,112,84),p=[(39.58,24.44),(39.40,24.22),(39.22,24.10),(39.12,23.99),(39.04,23.935)],z=[(4.6,0),(8.4,1)]),
 "ordu":dict(ad="Mekke ordusu",renk=(46,42,44),p=[(39.80,21.46),(39.60,21.75),(39.45,22.05),(39.36,22.4),(39.24,22.75),(39.10,23.05),(39.0,23.3),(38.91,23.50)],z=[(5.0,0),(9.0,1)])}
def egri(ad,n=600):
    p=np.array(YOL[ad]["p"],float);k=np.cos(np.radians(23.6));q=p*[k,1]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];s/=s[-1]
    t=np.linspace(0,1,n)
    return np.c_[PchipInterpolator(s,p[:,0])(t),PchipInterpolator(s,p[:,1])(t)]
def oran(ad,t):
    z=np.array(YOL[ad]["z"]);u=np.interp(t,z[:,0],z[:,1])
    d=np.linspace(-.25,.25,11);return float(np.mean(np.interp(t+d,z[:,0],z[:,1])))

# Sahneye göre sürüm (HARITA=kiyi | iki): yollar, kamera ve etiket anları. kam(t) = kamera zamanı; ET: yer etiketi, NAB: Bedir nabzı, KAY: kervan etiketinin sönmesi
import os
SUR=os.environ.get("HARITA","");kam_t=lambda t:t;ET,NAB,KAY,GOSTER=1.0,8.9,8.7,("kervan","muslim","ordu")
if SUR=="kiyi":                                  # kervan yoldan çevrilir, kıyıdan iner
    SURE=5.0;ET=-1;NAB=KAY=99;GOSTER=("kervan",);kam_t=lambda t:2.9+t*.75
    YOL["kervan"]["z"]=[(0,.27),(1.3,.395),(1.8,.405),(2.7,.50),(5.0,.61)]
if SUR=="iki":                                   # kervan kurtulur; iki topluluk Bedir'e yaklaşır
    SURE=7.2;ET=-1;NAB=5.6;KAY=2.6;kam_t=lambda t:5.9+t*.55
    YOL["kervan"]["z"]=[(-1,.72),(2.6,.985)];YOL["muslim"]["z"]=[(-.5,.05),(5.8,1)];YOL["ordu"]["z"]=[(-.5,.28),(5.6,1)]   # alt yazı 1230-1570 arasında: orduyu oradan çabuk geçir
