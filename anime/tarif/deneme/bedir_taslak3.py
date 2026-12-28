"""Bedir savaş taslağı 3: tek göz, Ebû Huzeyfe (r.a.). Duran kareler + ses; hareketli çekim yok (beğenilirse yapılır)."""
import sys, json, numpy as np; sys.path.insert(0,'/home/claude/uretim-hatti/anime'); import canli
def el(sure,z0,z1,x0=.5,y0=.5,x1=None,y1=None,titre=.0015,hz=2.0,s=1):   # elde kamera: yavaş yürüyüş + titreme
    r=np.random.default_rng(s); n=max(2,int(sure*hz)); x1=x0 if x1 is None else x1; y1=y0 if y1 is None else y1
    return [[round(sure*i/n,3),z0+(z1-z0)*i/n,x0+(x1-x0)*i/n+float(r.normal(0,titre)),y0+(y1-y0)*i/n+float(r.normal(0,titre))] for i in range(n+1)]
def k(ad,kr,sure,kam,etki=[],**q): return dict(ad=ad,kare=kr+'.jpg',sure=sure,kamera=kam,etki=etki,**q)
T=lambda n=45,g=.35,h=(14,4): dict(tur='toz',n=n,guc=g,hiz=list(h))
D=lambda g=.16: dict(tur='duman',guc=g,yer=[.5,.7],yari=[.8,.35])
siyah=[8,8,12]
C=[
k('saf','hz01',7.6,el(7.6,1.06,1.16,.5,.5,.55,.42),[T()],vurus=[dict(tur='renkten',sure=1.6,renk=siyah)]),
k('baba','hz02',5.6,el(5.6,1.15,1.75,.5,.35,.5,.27),[T(30)]),
k('el','hz03',4.0,el(4,1.08,1.2,.5,.48),[T(30)]),
k('uzak','hz04',7.2,el(7.2,1.12,1.5,.5,.45,.52,.33,.002),[T(),D(.10)]),
k('hirka','hz05y',4.2,el(4.2,1.05,1.2,.5,.45,.5,.5),[T(60,.5)]),
k('yay','bd30y',2.0,el(2,1.0,1.05,.5,.5,titre=.0008),[T(20,.4)],kirp=[0,.12,.74,.86]),
k('adim','hz07',1.4,el(1.4,1.1,1.3,.45,.6,titre=.012,hz=9),[T(80,.8,(90,-60))]),
k('hucum','hz08',5.2,el(5.2,1.1,1.42,.5,.5,titre=.011,hz=7),[T(110,.7,(-60,40)),D(.22)]),
k('darbe','hz09',2.8,el(2.8,1.25,1.15,.48,.45,titre=.014,hz=9,s=3),[T(120,.9,(120,-30)),D(.2)],vurus=[dict(tur='savrul',t=0,sure=.18,yon=[1,.2])]),
k('hucum2','hz08',2.6,el(2.6,1.75,2.1,.5,.34,titre=.014,hz=9,s=5),[T(130,.8,(-60,40)),D(.35)],vurus=[dict(tur='savrul',t=0,sure=.16,yon=[-1,0]),dict(tur='renkten',t=1.5,sure=1.1,renk=[214,208,196],ters=True)]),
k('sessiz','hz10',8.4,el(8.4,1.3,1.05,.5,.5,titre=.0012,hz=1),[T(50,.4,(5,14))],vurus=[dict(tur='renkten',sure=2.6,renk=[214,208,196])]),
k('dokunus','hz11',9.0,el(9,1.04,1.16,.45,.6,titre=.001,hz=1),[T(25,.3)]),
k('donus','hz12',4.4,el(4.4,1.02,1.08,.5,.5,titre=.001,hz=1),[T(30,.3)]),
k('son','hz12',8.0,el(8,1.0,1.06,.5,.55,.5,.42,titre=.0008,hz=1),[T(20,.25)],kirp=[.245,.03,.755,.525],vurus=[dict(tur='renkten',t=6.8,sure=1.2,renk=siyah,ters=True)]),
]
t=0
for c in C: c['sure']=round(c['sure']*24)/24; c['_t']=t; t+=c['sure']
json.dump([[c['ad'],c['_t'],c['sure']] for c in C],open('/tmp/sv/zaman4.json','w'))
if __name__=='__main__': print(t); canli.ciz({'cekimler':C},'/tmp/sv','/tmp/sv/sessiz4.mp4')
