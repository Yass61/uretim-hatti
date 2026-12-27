"""Bedir film sahnesi, ikinci kurgu: dönem dokusu, ok sahnesi, zikir temposu. Anime parlama/çizgi dili yok, ağır ve gerçekçi."""
import sys, json; sys.path.insert(0,'/home/claude/uretim-hatti/anime'); import canli
Z=lambda *k:[list(x) for x in k]
def v(ad,kl,a,b,sure=None,**k): return dict(ad=ad,video=kl+'.mp4',vbas=a,vson=b,sure=round((sure or b-a)*24)/24,**k)
def s(ad,kr,sure,kam,etki=[],**k): return dict(ad=ad,kare=kr+'.jpg',sure=sure,kamera=kam,etki=etki,**k)
T=lambda n=50,g=.5: dict(tur='toz',n=n,guc=g,hiz=[16,6])
C=[
v('karsi','g10',0,2.5,4.0,kirp=[0,.12,1,.95],vurus=[dict(tur='renkten',sure=1.2,renk=[8,8,12])]),
v('utbe','g01',0,5,6.2),
v('uckisi','g02',0,5,7.7),
v('kilic','g03',.3,2.9),
v('durus','fv5',0,3.4,isit=.45),
v('dovus','g06',.6,7.9),
s('dusen','bd08',2.8,Z([0,1.0,.5,.5],[2.8,1.12,.5,.55]),[T()]),
v('donus','g09',0,5,9.5),
v('bekle','g13',0,5,7.0),
v('atli','g17',.2,2.6),
v('birak','g30',0,2.3,kirp=[0,.12,.74,.86]),
v('ok','g31',0,3.6,7.0),
v('ok2','g31',5.35,6.0,vurus=[dict(tur='renkten',t=.35,sure=.28,ters=True)]),
v('carp','g32',0,4,4.4,vurus=[dict(tur='renkten',sure=.5)]),
v('hucum','g16',.1,3.4),
v('kusbakisi','fv12',.5,3.7,isit=.85),
v('icinde','g18',0,4.9),
v('icinde2','g18',6.9,9.0),
v('hezimet','g19',0,5,7.6),
s('silah','bd08',5.6,Z([0,1.0,.5,.5],[5.6,1.14,.6,.4]),[T(70)],kirp=[.12,.08,1,.58]),
v('zulfikar','g22',0,5,7.0),
s('sancak','b23',3.0,Z([0,1.02,.5,.45],[3,1.12,.55,.4]),[dict(tur='kumas',yer=[.62,.33],yari=[.42,.2],guc=.006,hiz=4)]),
s('son','b20',6.2,Z([0,1.18,.5,.72],[6.2,1.0,.5,.5]),[T(40,.35)],vurus=[dict(tur='renkten',t=5.2,sure=1.0,renk=[8,8,12],ters=True)]),
]
t=0
for c in C: c['sure']=round(c['sure']*24)/24; c['_t']=t; t+=c['sure']
json.dump([[c['ad'],c['_t'],c['sure'],c.get('video'),c.get('vbas'),c.get('vson')] for c in C],open('/tmp/sv/zaman3.json','w'))
if __name__=='__main__': print(t); canli.ciz({'cekimler':C},'/tmp/sv','/tmp/sv/sessiz3.mp4')
