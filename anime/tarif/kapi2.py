import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ortak import *
YUM=A+"sakin, hayranlıkla yumuşayan ve alçalan bir hikâye anlatıcısı erkek sesiyle, ağır ağır oku:"
SERT=A+"gerilimi yükselten, sert ve tok bir hikâye anlatıcısı erkek sesiyle oku:"
C=[
 dict(ad="esik",video=V+"b1.mp4",sure=4,bas=.7,son=.9,gerilim=.9,soz=[z("İçerideki ses birden kesildi.")],efekt=[[.05,"kapi",0]]),
 dict(ad="baslik",kare="e05.jpg",sure=2.7,gerilim=.9,baslik="KAPI\n2. Bölüm · Sayfa",etki=[al(.2)],kamera=kam(1.0,1.04,2.7),efekt=[[.05,"vurus",-5]]),
 dict(ad="perde",video=V+"b2.mp4",sure=3.5,bas=.15,son=.25,gerilim=.6,soz=[z("Kur'ân öğreten Habbâb (r.a.)|saklandı.")]),
 dict(ad="gizler",kare="b03.jpg",sure=3.5,bas=.15,son=.4,gerilim=.6,soz=[z("Hz. Fâtıma (r.anhâ)|sayfayı gizledi.")],etki=[al(.12),{"tur":"kumas","yer":[.5,.7],"yari":[.45,.25],"guc":.004,"hiz":2.5}],kamera=kam(1.02,1.1,3.5)),
 dict(ad="ses",kare="e05.jpg",sure=3,bas=.3,son=.35,gerilim=.8,soz=[z("Hz. Ömer (r.a.) sordu:|“Neydi o duyduğum ses?”",stil=SERT)],etki=[al(.2)],kamera=kam(1.25,1.32,3,.36,.45)),
 dict(ad="duymadin",kare="e05.jpg",sure=2.4,bas=.2,son=.4,gerilim=.7,soz=[z("Bir şey duymadın.","said")],etki=[al(.2)],kamera=kam(1.5,1.56,2.4,.68,.55)),
 dict(ad="duydum",kare="e05.jpg",sure=4,bas=.15,son=.3,gerilim=.95,soz=[z("“Duydum” dedi.|“Siz Müslüman olmuşsunuz!”",stil=SERT)],etki=[al(.22)],kamera=kam(1.2,1.4,4,.36,.42)),
 dict(ad="yurudu",video=V+"b3.mp4",sure=5,bas=.1,son=.35,gerilim=1.0,soz=[z("Saîd'in (r.a.) üzerine yürüdü."),z("Hz. Fâtıma (r.anhâ)|araya girdi."),z("Bir el kalktı.")]),
 dict(ad="karanlik",kare="siyah.jpg",sure=1.7,gerilim=0,kamera=kam(1,1,1.7),efekt=[[.02,"vurus",2]]),
 dict(ad="evet",video=V+"b4.mp4",sure=4,bas=.4,son=.8,gerilim=.35,soz=[z("Evet. Müslüman olduk.|Ne istersen yap!","fatima")]),
 dict(ad="kan",kare="b07.jpg",sure=5,bas=.4,son=.25,gerilim=.3,soz=[z("Hz. Ömer (r.a.)|kız kardeşinin yüzündeki kanı gördü.")],etki=[al(.12),toz(.2)],kamera=kam(1.3,1.12,5,.45,.6,.5,.55)),
 dict(ad="pisman",video=V+"b5.mp4",vbas=1.2,vson=3.75,sure=2.8,bas=.2,son=.7,gerilim=.2,soz=[z("Yaptığına pişman oldu.")]),
 dict(ad="ver",kare="e08.jpg",sure=4,bas=.4,son=.5,gerilim=.25,soz=[z("Kız kardeşinden|sayfayı istedi:|“Şu okuduğunuzu bana ver.”",stil=YUM)],etki=[al(.12),toz(.2)],kamera=kam(1.18,1.26,4,.5,.56)),
 dict(ad="temiz",kare="b03.jpg",sure=3.4,bas=.3,son=.7,gerilim=.25,soz=[z("Ona ancak temiz olan dokunur.","fatima")],etki=[al(.12)],kamera=kam(1.3,1.38,3.4,.5,.55)),
 dict(ad="yikandi",video=V+"b6.mp4",sure=4.5,bas=.3,son=.7,gerilim=.15,soz=[z("Mekke'nin çekindiği adam|kalktı, yıkandı.")]),
 dict(ad="aldi",kare="b11.jpg",sure=2.8,bas=.35,son=.6,gerilim=.08,soz=[z("Sayfayı eline aldı.")],etki=[al(.08),toz(.35,[4,-8])],kamera=kam(1.0,1.04,2.8)),
 dict(ad="tilavet",kare="b11.jpg",ayet_yer=1020,sure=12,bas=.5,son=.8,gerilim=0,tilavet=[20,14],meal="Şüphesiz ben Allah'ım. Benden başka ilâh yoktur. Bana kulluk et ve beni anmak için namaz kıl. (Tâhâ, 14)",etki=[al(.08),toz(.35,[4,-8])],kamera=kam(1.15,1.24,12,.5,.46)),
 dict(ad="guzel",video=V+"b7.mp4",sure=5,bas=.6,son=.7,gerilim=.1,soz=[z("Okudu ve şöyle dedi:|“Bu söz ne güzel, ne yüce!”",stil=YUM)]),
 dict(ad="cikti",video=V+"d6.mp4",sure=3.4,bas=.15,son=.35,gerilim=.2,soz=[z("Habbâb (r.a.)|saklandığı yerden çıktı.")]),
 dict(ad="dua",kare="b14.jpg",sure=6.5,bas=.3,son=.6,gerilim=.25,soz=[z("Dün Allah Resûlü'nü (s.a.v.) duydum.","habbab",ara=.25),z("Senin için dua ediyordu.","habbab")],etki=[al(.05),toz(.2,[3,-3])],kamera=kam(1.18,1.0,6.5,.5,.35,.5,.5)),
 dict(ad="gotur",kare="b12.jpg",sure=2.8,bas=.6,son=.6,gerilim=.3,soz=[z("Hz. Ömer (r.a.),|“Beni O'na götür” dedi.",stil=YUM)],etki=[al(.12),toz(.25)],kamera=kam(1.35,1.42,2.8,.5,.5)),
 dict(ad="kusandi",kare="k02.jpg",sure=3,bas=.2,son=.35,gerilim=.8,soz=[z("Ve kılıcını yeniden kuşandı.")],etki=[al(),toz(.25)],kamera=kam(1.5,1.6,3,.66,.6),efekt=[[.05,"kemer",-6]]),
 dict(ad="son",video=V+"b8.mp4",sure=4.6,gerilim=.95,kaynak="Kaynak: İbn Hişâm, es-Sîre",efekt=[[.4,"adim",-3],[1.1,"adim",-3],[1.8,"adim",-4],[2.5,"adim",-5],[3.2,"adim",-6]]),
]
yaz(2,"Kapı · 2. Bölüm: Sayfa",C,dict(
 said=dict(ses="Iapetus",ad="Saîd (r.a.)",stil=A+"tehlikeyi sezmiş, sakin kalmaya çalışan genç bir adam gibi, alçak sesle oku:"),
 fatima=dict(ses="Kore",ad="Hz. Fâtıma (r.anhâ)",tempo=1.05,stil=A+"korkmayan, dimdik duran, inancından emin genç bir kadın gibi, kararlı oku:"),
 habbab=dict(ses="Achird",ad="Habbâb (r.a.)",tempo=1.05,stil=A+"müjde veren, heyecanını tutan samimi bir adam gibi, alçak sesle oku:")))
