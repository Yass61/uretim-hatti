"""Bedir film sahnesi kurgusu. Hücumda kesmeler davulun vuruşuna oturur (VUR sn)."""
import sys, json; sys.path.insert(0,'/home/claude/uretim-hatti/anime'); import canli
VUR=.4017; R=lambda x: round(x*24)/24
Z=lambda *k:[list(x) for x in k]
def v(ad,kl,bas,sure,son=None,**k): return dict(ad=ad,video=kl+'.mp4',vbas=bas,vson=son or bas+sure,sure=R(sure),**k)
C=[
v('acilis','fv1',0,5.0,vurus=[dict(tur='renkten',sure=1.0,renk=[8,8,12])]),
v('kureys','fv3',0,4.0),
v('uckisi','sv2k',0,4.7,4.0),
v('kilic','fv4',.9,1.65),
v('durus','fv5',0,4.0),
v('dovus1','fv6',.2,4.15,vurus=[dict(tur='darbe',t=1.08,yon=[-.4,1],mer=[.45,.35],dur=.17)]),
v('gunes','fv7',0,1.25,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[1,0])]),
v('dovus2','fv6',4.3,3.1,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[-1,0])]),
v('dusen','fv8',.35,2.65),
v('donus','fv9',0,4.0),
v('toz','fv10',.2,3.8),
]
t=sum(c['sure'] for c in C); T0=t; b=0
def h(ad,kl,bas,n,**k):
    global b,t
    s=R(T0+(b+n)*VUR)-R(T0+b*VUR); b+=n; C.append(dict(ad=ad,video=kl+'.mp4',vbas=bas,vson=bas+s,sure=s,**k))
h('hucum1','sv5k',1.0,4)
h('toynak1','fv4a',.2,2,kirp=[.05,.12,.95,.94])
h('kosu','sv6k',.4,4,vurus=[dict(tur='savrul',t=0,sure=.18,yon=[1,0])])
h('toynak2','fv4a',1.5,2,kirp=[.05,.12,.95,.94])
h('hucum2','sv5k',3.1,2,vurus=[dict(tur='cizgi',mer=[.5,.4],guc=.55)])
h('carpisma','fv12',.5,8,vurus=[dict(tur='darbe',t=1.62,yon=[0,1],mer=[.5,.44],dur=.12)])
h('icinde','fv13',.95,22,vurus=[dict(tur='savrul',t=0,sure=.2,yon=[0,-1]),dict(tur='renkten',t=8.3,sure=.5,ters=True)])
C.append(v('zulfikar','fv14',0,7.4,4.0,vurus=[dict(tur='renkten',sure=1.5)]))
C.append(dict(ad='son',kare='sv9.jpg',sure=8.0,kamera=Z([0,1.18,.45,.62],[8,1.0,.5,.5]),etki=[dict(tur='toz',n=70,guc=.6,hiz=[8,14]),dict(tur='duman',guc=.10,yer=[.5,.6],yari=[.7,.3])],vurus=[dict(tur='renkten',t=7.0,sure=1.0,renk=[8,8,12],ters=True)]))
t=0
for c in C: c['_t']=round(t,3); t+=round(c['sure']*24)/24
json.dump([[c['ad'],c['_t'],c['sure'],c.get('video'),c.get('vbas'),c.get('vson')] for c in C],open('/tmp/sv/zaman2.json','w'))
if __name__=='__main__': print(t); canli.ciz({'cekimler':C},'/tmp/sv','/tmp/sv/sessiz2.mp4')
