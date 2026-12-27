import sys, json; sys.path.insert(0,'/home/claude/uretim-hatti/anime'); import canli
Z=lambda *k:[list(x) for x in k]
C=[
dict(ad='genis',kare='sv1.jpg',sure=2.8,kamera=Z([0,1.0,.5,.5],[2.8,1.13,.5,.45]),etki=[dict(tur='toz',n=50,guc=.4)]),
dict(ad='yuruyus',video='sv2k.mp4',vbas=.3,vson=3.5,sure=3.2),
dict(ad='kabza',kare='sv3.jpg',sure=1.5,kamera=Z([0,1.05,.5,.5],[1.5,1.22,.55,.55]),etki=[dict(tur='pirilti',a=[.55,.53],b=[.75,.66],bas=.35,sure=.5,en=.03,guc=1.2)]),
dict(ad='nefes',kare='sv2.jpg',sure=1.1,kamera=Z([0,2.7,.5,.19],[1.1,2.95,.5,.19])),
dict(ad='toynak',kare='sv4.jpg',sure=.62,kamera=Z([0,1.05,.5,.5],[.62,1.18,.45,.6]),vurus=[dict(tur='darbe',t=.08,yon=[.2,1],mer=[.42,.58],dur=.12)]),
dict(ad='hucum1',video='sv5k.mp4',vbas=.9,vson=2.9,sure=2.0,vurus=[dict(tur='cizgi',bas=1.1,mer=[.5,.45],guc=.55)]),
dict(ad='kosu',video='sv6k.mp4',vbas=.4,vson=2.1,sure=1.7,vurus=[dict(tur='savrul',t=0,sure=.2,yon=[1,0])]),
dict(ad='toynak2',kare='sv4.jpg',sure=.42,kamera=Z([0,1.7,.4,.6],[.42,1.95,.4,.62]),vurus=[dict(tur='darbe',t=.04,yon=[-.3,1],mer=[.42,.6],dur=.08)]),
dict(ad='hucum2',video='sv5k.mp4',vbas=2.9,vson=4.0,sure=1.1,vurus=[dict(tur='cizgi',mer=[.5,.4],guc=.7)]),
dict(ad='kosu2',video='sv6k.mp4',vbas=2.4,vson=3.3,sure=.9,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[-1,0]),dict(tur='cizgi',mer=[.5,.5],guc=.5)]),
dict(ad='carpisma',kare='sv7.jpg',sure=1.25,kamera=Z([0,1.0,.5,.46],[1.25,1.25,.5,.46]),vurus=[dict(tur='darbe',t=.04,yon=[1,.3],mer=[.5,.46],dur=.3),dict(tur='kivil',t=.12,yer=[.5,.46],n=70)]),
dict(ad='dovus1',video='sv8k.mp4',vbas=.6,vson=2.0,sure=1.4,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[1,.2])]),
dict(ad='carpisma2',kare='sv7.jpg',sure=.5,kirp=[.18,.25,.82,.67],kamera=Z([0,1.0,.5,.5],[.5,1.15,.5,.5]),vurus=[dict(tur='darbe',t=.0,yon=[-1,.4],dur=.12),dict(tur='kivil',t=.05,yer=[.5,.5],n=50)]),
dict(ad='dovus2',video='sv8k.mp4',vbas=2.5,vson=4.0,sure=1.6,vurus=[dict(tur='darbe',t=1.12,yon=[.6,1],mer=[.55,.45],dur=.2)]),
dict(ad='sonra',kare='sv9.jpg',sure=4.0,kamera=Z([0,1.16,.45,.6],[4,1.0,.5,.5]),etki=[dict(tur='toz',n=70,guc=.6,hiz=[8,14]),dict(tur='duman',guc=.10,yer=[.5,.6],yari=[.7,.3])]),
]
t=0
for c in C: c['_t']=round(t,3); t+=round(c['sure']*24)/24
json.dump([[c['ad'],c['_t'],c['sure']] for c in C],open('/tmp/sv/zaman.json','w'))
if __name__=='__main__':
    print(t); canli.ciz({'cekimler':C},'/tmp/sv','/tmp/sv/sessiz.mp4')
