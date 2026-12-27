"""Sahne sesleri. ortam: sahnenin altındaki sürekli ses; ses: [saniye, ad, dB]. Tilavette ve Hz. Peygamber'in (s.a.v.) sözlerinde efekt yok, yalnız hafif ortam."""
L=["lamba",-13]; G=["gece",-13]; S=["ruzgar_agac",-9]; C=["ruzgar_acik",-7]; K=["kus",-10]; H=["ruzgar_acik",-13]; Y=None
KARE={}   # kare ya da klip adı → ortam
for o,ad in((L,"g02 k02 h09 k07 kilic* e05 b03 b07 e08 b11 b12 b2* b3* b4* b5* b6* b7* d6* c3* c4* c06 f04 c08 n04 n06 n07 d02 m04b m20b m13* p13* m17 r04 a01b a02 a03b a07 w10 w11 y04 y01b z01 z02 z02k* m14b v01*"),
 (G,"g10 g11 w4-yuruyus* w2-ayak* w5-karsilasma* k12 yumruk* v12* h13 b1* b14 c1* c2* c03 c5* n01 n2* d1* m03 m12 m16 m19 r08b r09 r10b r11 r11k* q06 q06k* x08b a04 f4 f5 f6 w01k* w04k* w04 w06b w03 x03k* x05b x06 y02 y05 y06 y08 y09 y07k* y09k* z11 z11k*"),
 (S,"v03* v04* v05* v07* v08* g06 v13* b8* c8* d3* d4* p1* m02 m06 m15 s01k* s01b s02b s03 s07b s08 s10b s11 t01 t02 t03k* t03b t04 t05 t06b t07 t08b f1b u05 u06 z04m* z08m* z07 a05 a05k* a06b"),
 (C,"p5* p18* r01 r02 r03 r05k* r06 r14 r14k* r15b s04k* f2 f2k* f3 u10k* w02 x01 x04b x07 x10k* x11b g1c"),
 (H,"r06b r12 x09"),(K,"z10b q01 q02 q03b q04 q05b q07 t09 t09k* t10b"),(["ates",-9],"w07 w08b w08k* w05 w09"),(["sert_ruzgar",-9],"x02"),(["dalga",-1],"y03k*"),(Y,"s05b s06 s09 z03 z06 siyah")):
    for a in ad.split(): KARE[a]=o
A="atempo=1.35"
SES={1:dict(mekke=[(0,"adim_cakil",-16)],yuk=[(.9,"kumas",-8)],evet=[(0,"kumas",-14)],el=[(.2,"kumas",-12)],gider=[(0,"adim_cakil",-10),(2.7,"adim_cakil",-15)],kusandi=[(1.2,"deri",-4)],nereye=[(0,"adim_agir",-10)]),
2:dict(perde=[(.2,"kumas",-4)],gizler=[(.2,"kagit",-12)],yurudu=[(0,"adim_agir",-6),(2.6,"kumas",-5)],ver=[(.1,"kumas",-12)],yikandi=[(.2,"su",-7),(2.2,"su",-10)],aldi=[(.1,"kagit",-15)],cikti=[(.1,"kumas",-5)],kusandi=[(1.2,"deri",-4)]),
3:dict(aralik=[(.1,"gicirti",-11)],hamza=[(.2,"kumas",-10)],kabza=[(.2,"deri",-3)],saflar=[(0,"adim_tas",-9),(1.6,"adim_cakil",-10),(3.4,"adim_tas",-11)],son=[(0,"adim_tas",-10),(2.2,"adim_tas",-14)]),
4:dict(sabah=[(.2,"adim_agir",-14)],medine=[(0,"adim_agir",-9),(2.2,"adim_agir",-12)],yazdi=[(.4,"kalem",-9)],gonderdi=[(.4,"kagit",-13),(.1,"deri",-9)],okudu=[(.2,"kagit",-13)],anladi=[(.1,"kagit",-17)],kapi=[(.1,"gicirti",-11)],son=[(0,"adim_agir",-10),(2.3,"adim_agir",-13)]),
5:dict(hudeybiye=[(.1,"kumas",-14)],baris=[(.5,"kalem",-14)],yuru=[(0,"adim_agir",-7),(2.1,"adim_agir",-11)],gece=[(0,"adim_agir",-13),(2.4,"adim_agir",-14),(4.8,"adim_agir",-15)],one=[(0,"adim_agir",-7),(2.,"adim_agir",-9)],son=[(0,"adim_cakil",-14)]),
6:dict(ebumusa=[(0,"adim_cakil",-15)],girdi=[(0,"adim_cakil",-10)],hamd=[(3.2,"adim_cakil",-12)],osman=[(0,"adim_agir",-13)]),
7:dict(at=[(0,"at",-1,A),(1.7,"at",-5,A)],cikti=[(0,"adim_tas",-9)],dondu=[(2.5,"adim_tas",-15)],cokdu=[(1.6,"kumas",-5)]),
8:dict(oturtun=[(1.2,"kumas",-7)],yazdirdi=[(.3,"kalem",-9),(3.6,"kagit",-11)],minber=[(0,"adim_tas",-9)],endise=[(0,"kumas",-14)]),
9:dict(kayip=[(0,"adim_tas",-12)],esir=[(0,"adim_tas",-8),(1.9,"adim_tas",-10)],mescid=[(0,"adim_cakil",-14)],bahce=[(0,"adim_cakil",-9)],soz=[(.2,"kumas",-14)]),
10:dict(geldi=[(0,"adim_tas",-6)],baslik=[(.05,"kirbac",-3)],yaris=[(0,"at",0,A),(1.75,"at",-3,A),(.12,"at",-6,A)],kimi=[(0,"at",0,A),(1.75,"at",-1,A),(.13,"at",-5,A)],vurdu=[(.05,"kirbac",1),(.85,"kirbac2",3)],mektup=[(.5,"deri",-4),(4.6,"kagit",-11)],geldiler=[(0,"adim_tas",-6)],nerede=[(3.6,"deri",0)],hak=[(.3,"kirbac2",-9)],son=[(0,"adim_cakil",-6),(3.4,"adim_cakil",-12)]),
11:dict(cuval=[(0,"adim_agir",-5),(2.1,"adim_agir",-8)],nobet=[(0,"adim_agir",-7),(2.,"adim_agir",-9)],nobet2=[(0,"adim_agir",-11),(2.4,"adim_agir",-13)],deri=[(.2,"deri",-5)],pisirir=[(.4,"kumas",-5)]),
12:dict(yol=[(0,"adim_agir",-8),(2.1,"adim_agir",-11)],haber=[(0,"at",-1,A)],avf=[(0,"adim_cakil",-9)],son=[(0,"adim_agir",-9),(2.3,"adim_agir",-13)]),
13:dict(cenaze=[(0,"kumas",-15)],kirilacak=[(.05,"kirilma",-7)],sordular=[(0,"adim_tas",-15)]),
14:dict(abdullah=[(0,"adim_tas",-7),(1.8,"adim_tas",-10)],kirildi=[(.05,"kirilma",-6)],tasidi=[(0,"adim_agir",-11),(2.2,"adim_agir",-13)])}
DEG={"adim":("adim1",-9),"kapi":("kapi1",-4),"kapivur":("vur1",-1)}   # eski yapay efekt → gerçek kayıttan türetilen
def koy(n,C):
    kul=set()
    for c in C:
        s=c.get("sonra") or []; s=[s] if isinstance(s,dict) else s
        for q in [c]+[u["cekim"] for u in s]:
            a=q["video"].split("/")[-1][:-4]+"*" if q.get("video") else q["kare"][:-4]
            assert a in KARE,(n,q["ad"],a)
            if KARE[a]: q["ortam"]=list(KARE[a])
        c["efekt"]=[[t,DEG.get(e,(e,0))[0],d+DEG.get(e,(e,0))[1]] for t,e,d in c.get("efekt",[])]
        x=SES.get(n,{}).get(c["ad"])
        if x: c["ses"]=[list(y) for i,y in enumerate(x) if not(y[1].startswith("adim") and any(z[1]==y[1] for z in x[:i]))]; kul.add(c["ad"])   # yürüyüş sahne sonuna kadar tek parça
        if n==10 and c["ad"] in("baslik","vurdu"): c["efekt"]=[]
        if n==10 and c["ad"]=="vurdu": c["bas"]=1.5; c["sure"]+=1.2
    eks=set(SES.get(n,{}))-kul; assert not eks,(n,eks)
