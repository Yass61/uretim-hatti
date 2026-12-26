import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ortak import *
TOK=A+"kalın, tok, göğüsten gelen pes sesli, heybetli bir adam gibi, "
C=[
 dict(ad="sabah",video=V+"p1.mp4",sure=5,bas=.6,son=.5,gerilim=.5,soz=[z("Sabah üç arkadaş|buluşacaktı.",ara=.5),z("İki kişi geldi.")]),
 dict(ad="baslik",kare="m02.jpg",sure=2.8,gerilim=.6,baslik="KAPI\n4. Bölüm · Gelmeyen",etki=[toz(.25,[8,-2])],kamera=kam(1.0,1.05,2.8),efekt=[[.05,"vurus",-6]]),
 dict(ad="gelmeyen",kare="m02.jpg",sure=3.4,bas=.2,son=.6,gerilim=.6,soz=[z("Gelmeyen,|Hişâm'dı (r.a.).")],etki=[toz(.25,[8,-2])],kamera=kam(1.3,1.2,3.4,.4,.42)),
 dict(ad="soz",kare="m03.jpg",sure=8.5,bas=.2,son=.3,gerilim=.45,soz=[z("Mekke'den Medine'ye|göç edeceklerdi.",ara=.3),z("Hz. Ömer (r.a.) de|aralarındaydı.",ara=.3),z("Önceden sözleşmişlerdi:")],etki=[al(.1)],kamera=kam(1.0,1.18,8.5,.5,.55)),
 dict(ad="kural",kare="m03.jpg",sure=6,bas=.15,son=.6,gerilim=.6,soz=[z("Sabah orada olmayan|yakalanmıştır.","omer",ara=.35,stil=TOK+"alçak sesle ve kesin oku:"),z("Diğerleri yola çıksın.","omer",stil=TOK+"alçak sesle ve kesin oku:")],etki=[al(.1)],kamera=kam(1.35,1.48,6,.5,.52)),
 dict(ad="medine",video=V+"p5.mp4",sure=4.5,bas=.3,son=.4,gerilim=.3,soz=[z("Hz. Ömer (r.a.)|yola çıktı.")]),
 dict(ad="kaldi",kare="m12.jpg",sure=3.6,bas=.2,son=.5,gerilim=.65,soz=[z("Hişâm (r.a.)|Mekke'de kaldı.")],etki=[toz(.15)],kamera=kam(1.05,1.2,3.6,.45,.55),efekt=[[.05,"kapi",-6]]),
 dict(ad="zor",kare="m04b.jpg",sure=8,bas=.2,son=.9,gerilim=.8,soz=[z("Onu alıkoymuşlardı.",ara=.35),z("Dininden dönmesi için|zorladılar.",ara=.45),z("Sonunda dayanamadı.")],etki=[toz(.4,[2,-5])],kamera=kam(1.0,1.2,8,.55,.55)),
 dict(ad="cozuk",kare="m20b.jpg",sure=6,bas=.4,son=.6,gerilim=.45,soz=[z("Artık bağlı değildi.",ara=.45),z("Ama Medine'ye gitmedi.")],etki=[toz(.4,[2,-5])],kamera=kam(1.0,1.1,6,.5,.55)),
 dict(ad="tovbe",kare="m06.jpg",sure=8,bas=.3,son=.5,gerilim=.55,soz=[z("Medine'de,|onun gibiler için|şöyle deniyordu:",ara=.25),z("“Allah onların tövbesini|kabul etmez.”")],etki=[toz(.15)],kamera=kam(1.0,1.12,8,.5,.5)),
 dict(ad="omerde",kare="d02.jpg",sure=3.6,bas=.15,son=.6,gerilim=.55,soz=[z("Hz. Ömer (r.a.) de|böyle diyordu.")],etki=[al(.08)],kamera=kam(1.0,1.08,3.6,.5,.6)),
 dict(ad="kendisi",kare="m20b.jpg",sure=4.6,bas=.25,son=1.0,gerilim=.6,soz=[z("Hişâm (r.a.) da|kendisi için|aynısını düşünüyordu.")],etki=[toz(.4,[2,-5])],kamera=kam(1.35,1.5,4.6,.62,.6)),
 dict(ad="indi",kare="m14b.jpg",sure=3,bas=.5,son=.5,gerilim=.1,soz=[z("Sonra bir âyet indi.")],etki=[al(.1),toz(.5,[2,-9])],kamera=kam(1.0,1.03,3,.5,.5)),
 dict(ad="tilavet",kare="m14b.jpg",ayet_yer=920,sure=20,bas=.4,son=.9,gerilim=0,tilavet=[39,53],meal="De ki: Ey kendi aleyhlerine aşırı giden kullarım! Allah'ın rahmetinden umudunuzu kesmeyin. Allah bütün günahları bağışlar. O, çok bağışlayandır, çok merhamet edendir. (Zümer, 53)",etki=[al(.1),toz(.5,[2,-9])],kamera=kam(1.03,1.09,20,.5,.5)),
 dict(ad="yazdi",video=V+"p13.mp4",sure=5,bas=.4,son=.4,gerilim=.1,soz=[z("Hz. Ömer (r.a.)|bu âyeti kendi eliyle|bir sayfaya yazdı.")]),
 dict(ad="gonderdi",kare="m15.jpg",sure=4,bas=.15,son=.5,gerilim=.15,soz=[z("Sayfayı Mekke'ye,|Hişâm'a (r.a.)|gönderdi.")],etki=[toz(.25)],kamera=kam(1.12,1.0,4,.5,.6)),
 dict(ad="okudu",kare="m16.jpg",sure=8,bas=.4,son=.6,gerilim=.3,soz=[z("Hişâm (r.a.) onu|Mekke'nin dışında,|bir vadide okudu.",ara=.4),z("Bir daha okudu.",ara=.4),z("Anlayamadı.")],etki=[toz(.2,[3,-3])],kamera=kam(1.0,1.16,6,.5,.6)),
 dict(ad="anlat",kare="m16.jpg",sure=3.4,bas=.3,son=.9,gerilim=.15,soz=[z("Allah'ım, bunu bana anlat.","hisam")],etki=[toz(.2,[3,-3])],kamera=kam(1.45,1.6,3.4,.5,.68)),
 dict(ad="anladi",kare="m17.jpg",sure=6,bas=.3,son=.7,gerilim=.05,soz=[z("Sonra anladı.",ara=.4),z("Âyet, onun gibiler için|inmişti.")],etki=[al(.16),toz(.45,[3,-9])],kamera=kam(1.0,1.16,6,.5,.5)),
 dict(ad="kapi",kare="m19.jpg",sure=4.4,bas=.3,son=1.0,gerilim=.05,soz=[z("Kapandı sandığı kapı|açıktı.")],etki=[al(.1),toz(.3,[2,-6])],kamera=kam(1.0,1.18,4.4,.3,.6)),
 dict(ad="son",video=V+"p18.mp4",sure=8,bas=.4,son=2.4,gerilim=.2,soz=[z("Devesine bindi.",ara=.4),z("O sabah gelemeyen yolcu,|Medine'ye vardı.",stil=A+"sakin, içten ve hürmetli bir hikâye anlatıcısı erkek sesiyle, ağır ağır, son sözü alçaltarak oku:")],kaynak="Kaynak: İbn Hişâm, es-Sîre 1/474-476"),
]
yaz(4,"Kapı · 4. Bölüm: Gelmeyen",C,dict(
 hisam=dict(ses="Umbriel",ad="Hişâm (r.a.)",stil=A+"kalınca, pes sesli genç bir erkek gibi, dertli ve içten dua eder gibi, fısıldamadan, alçak perdeden, ağır oku:")))
