import json
toz=lambda g=.3,h=[10,-7]:{"tur":"toz","n":30,"guc":g,"hiz":h}
al=lambda g=.12:{"tur":"alev","guc":g}
N="anlatici"
def z(m,k=N,**a):
    x=a.pop("bol",None); assert not x or x.replace("|"," ")==m,m; return {"kim":k,"metin":m,**a,**({"bol":x.split("|")} if x else {})}
C=[
 dict(ad="kilic",video="../../klip/kilic.mp4",sure=2.7,bas=.9,son=1.0,gerilim=.55,soz=[z("Bu kılıç, Allah Resûlü'nü (s.a.v.) öldürmek için evden çıktı.",bol="Bu kılıç,|Allah Resûlü'nü (s.a.v.)|öldürmek için evden çıktı.")],efekt=[[.68,"kilic",-6]],
   sonra=[dict(oran=.40,cekim=dict(ad="kemer",kare="k02.jpg",sure=2,gerilim=.7,etki=[al(),toz(.25)],kamera=[[0,1.35,.55,.42],[2,1.42,.55,.42]])),dict(oran=.68,cekim=dict(ad="esik",video="../../video/omer-video/v01.mp4",sure=3,gerilim=.8))]),
 dict(ad="hucre",kare="g02.jpg",sure=5,bas=.7,son=.8,gerilim=.25,soz=[z("Onu taşıyan adam, bir gün O'nun yanına defnedilecekti.",bol="Onu taşıyan adam,|bir gün O'nun yanına|defnedilecekti.",stil="Aşağıdaki cümleyi Türkçe, çok sakin, alçak ve hürmetli bir hikâye anlatıcısı erkek sesiyle, ağır ağır oku:")],etki=[al(.08),toz(.25,[5,-6])],kamera=[[0,1.0,.5,.5],[5,1.06,.5,.52]]),
 dict(ad="baslik",kare="g02.jpg",sure=2.7,gerilim=.9,baslik="KAPI\n1. Bölüm · Kılıç",etki=[al(.08),toz(.25,[5,-6])],kamera=[[0,1.06,.5,.52],[2.9,1.10,.5,.53]],efekt=[[.05,"vurus",-5]]),
 dict(ad="mekke",video="../../video/omer-video/v03.mp4",sure=4,bas=.3,son=.35,gerilim=.3,soz=[z("Mekke. Müslümanlar evlerini bırakıp Habeşistan'a gidiyor.",bol="Mekke.|Müslümanlar evlerini bırakıp|Habeşistan'a gidiyor.")]),
 dict(ad="yuk",video="../../video/omer-video/v04.mp4",kirp=[.07,.13,.94,1],sure=5,bas=.25,son=.55,gerilim=.45,soz=[z("Ümmü Abdullah (r.anhâ) yol hazırlığındaydı.",bol='Ümmü Abdullah (r.anhâ)|yol hazırlığındaydı.'),z("Başında biri durdu.")]),
 dict(ad="basinda",video="../../video/omer-video/v05.mp4",sure=4,bas=.2,son=.45,gerilim=.75,soz=[z("Hz. Ömer (r.a.). O gün henüz Müslüman değildi. Onlara çok eziyet etmişti.",bol='Hz. Ömer (r.a.).|O gün henüz Müslüman değildi.|Onlara çok eziyet etmişti.')],efekt=[[.05,"vurus",-12]],
   sonra=[dict(oran=.66,cekim=dict(ad="ip",kare="g06.jpg",sure=2,gerilim=.7,etki=[toz(.2)],kamera=[[0,1.12,.5,.5],[2,1.16,.5,.5]]))]),
 dict(ad="gidiyorsunuz",video="../../video/omer-video/v05.mp4",vbas=1.6,kirp=[.44,.0,1,.56],sure=2,bas=.35,son=.5,gerilim=.6,soz=[z("Demek gidiyorsunuz.","omer")]),
 dict(ad="evet",kare="g06.jpg",sure=3.6,bas=.25,son=.6,gerilim=.5,soz=[z("Evet, vallahi. Bize eziyet ettiniz.","ummu",bol='Evet, vallahi.|Bize eziyet ettiniz.')],etki=[toz(.2)],kamera=[[0,1.28,.5,.5],[3.6,1.36,.5,.5]]),
 dict(ad="el",video="../../video/omer-video/v07.mp4",sure=3.4,bas=1.1,son=.8,gerilim=.15,soz=[z("Allah yoldaşınız olsun.","omer",stil="Aşağıdaki cümleyi Türkçe, gür sesli sert bir adamın birden yumuşayan, hüzünlü ve alçak sesiyle, ağır ağır oku:")]),
 dict(ad="gider",video="../../video/omer-video/v08.mp4",sure=5,bas=.4,son=.5,gerilim=.2,soz=[z("Dönüp gitti. Ümmü Abdullah onda ilk kez bir yumuşaklık gördü.",bol='Dönüp gitti.|Ümmü Abdullah onda ilk kez|bir yumuşaklık gördü.')]),
 dict(ad="aksam",kare="h09.jpg",sure=5.5,bas=.25,son=.6,gerilim=.3,soz=[z("Kocasına anlattı. Kocası inanmadı: O adam Müslüman olmazdı.",bol='Kocasına anlattı.|Kocası inanmadı:|O adam Müslüman olmazdı.')],etki=[al(.16),toz(.2)],kamera=[[0,1.03,.5,.5],[5.5,1.08,.5,.55]]),
 dict(ad="kusandi",kare="k02.jpg",sure=3.6,bas=.3,son=.4,gerilim=.8,soz=[z("Bir gün, Hz. Ömer (r.a.) kılıcını kuşandı.",bol='Bir gün, Hz. Ömer (r.a.)|kılıcını kuşandı.')],etki=[al(),toz(.25)],kamera=[[0,1.5,.66,.6],[3.6,1.6,.68,.6]],efekt=[[.05,"kemer",-6]]),
 dict(ad="ev",kare="g10.jpg",sure=6.5,bas=.35,son=.45,gerilim=.35,soz=[z("Safâ'nın yanında bir evde, Allah Resûlü (s.a.v.) ve kırka yakın mümin toplanmıştı.",bol="Safâ'nın yanında bir evde,|Allah Resûlü (s.a.v.)|ve kırka yakın mümin toplanmıştı.")],etki=[al(.12),toz(.2,[5,-5])],kamera=[[0,1.0,.5,.5],[3.4,1.03,.5,.5],[3.41,1.7,.5,.62],[6.5,1.76,.5,.62]]),
 dict(ad="yurur",video="../../video/omer-video/w4-yuruyus.mp4",kirp=[.06,.016,.94,.894],sure=3.4,bas=.5,son=1.3,gerilim=.9,soz=[z("Oraya gidiyordu.")],efekt=[[.35,"adim",-4],[.95,"adim",-4],[1.55,"adim",-5],[2.15,"adim",-6],[2.75,"adim",-7]]),
 dict(ad="durur",video="../../klip/w2-ayak.mp4",vbas=.4,sure=3,bas=.15,son=.35,gerilim=.6,soz=[z("Yolda Nuaym (r.a.) çıktı karşısına.",bol='Yolda Nuaym (r.a.)|çıktı karşısına.')],efekt=[[.6,"adim",0],[1.5,"adim",3]]),
 dict(ad="gizli",kare="g11.jpg",sure=3.2,bas=.2,son=.4,gerilim=.6,soz=[z("O da Müslümandı ama bunu gizliyordu.",bol='O da Müslümandı|ama bunu gizliyordu.')],etki=[al(.12),{"tur":"kumas","yer":[.5,.75],"yari":[.45,.2],"guc":.004,"hiz":3}],kamera=[[0,1.04,.5,.5],[3.2,1.1,.5,.47]]),
 dict(ad="nereye",video="../../video/omer-video/w5-karsilasma.mp4",sure=4,bas=.3,son=.45,gerilim=.65,soz=[z("Nereye, ey Ömer?","nuaym",ara=.7),z("Niyetini söyledi.")]),
 dict(ad="don",kare="k12.jpg",sure=2.6,bas=.7,son=.35,gerilim=.8,soz=[z("Sen önce kendi evine dön.","nuaym",stil="Aşağıdaki cümleyi Türkçe, korkusunu bastırıp kararlı konuşan genç bir adam gibi, alçak sesle oku:")],etki=[al(.1),toz(.2)],kamera=[[0,1.7,.62,.52],[2.6,1.78,.62,.52]]),
 dict(ad="yumruk",video="../../klip/yumruk.mp4",sure=5,bas=.2,son=.9,gerilim=1.0,soz=[z("Enişten Saîd ve kız kardeşin Fâtıma…","nuaym",ara=.45),z("Vallahi, ikisi de Müslüman oldu.","nuaym")],efekt=[[4.6,"vurus",-6]]),
 dict(ad="donus",video="../../video/omer-video/v12.mp4",sure=2.6,gerilim=.9,efekt=[[.6,"adim",2],[1.3,"adim",2],[2.0,"adim",0]]),
 dict(ad="kapi",kare="h13.jpg",sure=5,bas=.3,son=.5,gerilim=.55,soz=[z("Kız kardeşinin kapısına geldi.",ara=.5),z("İçeriden bir ses geliyordu.",stil="Aşağıdaki cümleyi Türkçe, fısıltıya yakın, merakla yavaşlayan bir hikâye anlatıcısı erkek sesiyle oku:")],etki=[al(.12),toz(.3)],kamera=[[0,1.0,.5,.5],[2.5,1.02,.5,.5],[2.51,1.5,.5,.45],[5,1.56,.5,.45]]),
 dict(ad="tilavet",kare="k07.jpg",sure=9,bas=.4,son=.5,gerilim=0,tilavet=[20,[1,2]],meal="Tâ-hâ. Kur'ân'ı sana sıkıntıya düşesin diye indirmedik. (Tâhâ, 1-2)",etki=[al(.08),toz(.35,[4,-8])],kamera=[[0,1.05,.5,.55],[9,1.18,.5,.6]]),
 dict(ad="acar",video="../../video/omer-video/v13.mp4",sure=4.4,bas=.5,son=2.4,en_az=4.9,gerilim=.8,soz=[z("Kapıyı açtı.")],efekt=[[1.2,"kapi",0]],kaynak="Kaynak: İbn Hişâm, es-Sîre"),
]
A="Aşağıdaki cümleyi Türkçe, "
F=dict(ad="Kapı · 1. Bölüm: Kılıç",kareler="omer-kare",ugultu=True,sesler=dict(
 anlatici=dict(ses="Enceladus",ad="",tempo=1.2,stil=A+"sakin, tok, gerilim kuran bir hikâye anlatıcısı erkek sesiyle, doğal hızda oku:"),
 nuaym=dict(ses="Puck",ad="Nuaym (r.a.)",tempo=1.05,stil=A+"endişeyle birini durduran genç bir adam gibi oku:"),
 ummu=dict(ses="Sulafat",ad="Ümmü Abdullah (r.anhâ)",tempo=1.12,stil=A+"kırgın ama dik duran, sesini yükseltmeyen genç bir kadın gibi oku:"),
 omer=dict(ses="Alnilam",ad="Hz. Ömer (r.a.)",stil=A+"gür ve sert sesli, heybetli bir adam gibi, kısa ve tok oku:")),cekimler=C)
json.dump(F,open('anime/kapi-1-film.json','w'),ensure_ascii=False,indent=1)
