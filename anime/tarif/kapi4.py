import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ortak import *
TOK=A+"kalın, tok, göğüsten gelen pes sesli, heybetli bir adam gibi, "
C=[
 dict(ad="sabah",video=V+"p1.mp4",sure=5,bas=.6,son=.5,gerilim=.5,soz=[z("Sabah üç kişi buluşacaktı.",ara=.5),z("İki kişi geldi.")]),
 dict(ad="baslik",kare="m02.jpg",sure=2.8,gerilim=.6,baslik="KAPI\n4. Bölüm · Gelmeyen",etki=[toz(.25,[8,-2])],kamera=kam(1.0,1.05,2.8),efekt=[[.05,"vurus",-6]]),
 dict(ad="soz",kare="m03.jpg",sure=5,bas=.2,son=.3,gerilim=.5,soz=[z("Mekke'den Medine'ye|göç edeceklerdi."),z("Sözleşmişlerdi:")],etki=[al(.1)],kamera=kam(1.0,1.12,5,.5,.55)),
 dict(ad="kural",kare="m03.jpg",sure=6,bas=.15,son=.6,gerilim=.6,soz=[z("Sabah orada olmayan|yakalanmıştır.","omer",ara=.35,stil=TOK+"alçak sesle ve kesin oku:"),z("Diğerleri yola çıksın.","omer",stil=TOK+"alçak sesle ve kesin oku:")],etki=[al(.1)],kamera=kam(1.35,1.48,6,.5,.52)),
 dict(ad="gelmedi",kare="m02.jpg",sure=3,bas=.2,son=.4,gerilim=.65,soz=[z("Hişâm (r.a.)|gelmedi.")],etki=[toz(.25,[8,-2])],kamera=kam(1.3,1.2,3,.4,.42)),
 dict(ad="alikondu",kare="m04.jpg",sure=3.5,bas=.15,son=.7,gerilim=.7,soz=[z("Mekke'de alıkonmuştu.")],etki=[toz(.4,[2,-5])],kamera=kam(1.0,1.14,3.5,.55,.55)),
 dict(ad="medine",video=V+"p5.mp4",sure=4.5,bas=.2,son=.4,gerilim=.15,soz=[z("Hz. Ömer (r.a.),|Ayyâş'la (r.a.)|Medine'ye vardı.")]),
 dict(ad="golge",kare="m06.jpg",sure=6,bas=.25,son=.35,gerilim=.75,soz=[z("Ama Ebû Cehil|peşlerinden geldi."),z("Ayyâş'ın (r.a.)|ana bir kardeşiydi.")],etki=[toz(.15)],kamera=kam(1.0,1.1,6,.5,.5),efekt=[[.05,"kapi",-6]]),
 dict(ad="yemin",kare="m07.jpg",sure=7,bas=.2,son=.5,gerilim=.6,soz=[z("Annen yemin etti.","ebucehil",ara=.3),z("Seni görmeden|saçını taramayacak,|gölgeye girmeyecek.","ebucehil")],etki=[toz(.25,[5,-3])],kamera=kam(1.0,1.16,7,.5,.6)),
 dict(ad="gitme",kare="m08.jpg",sure=8,bas=.2,son=.6,gerilim=.5,soz=[z("Seni dininden döndürecekler.","omer",ara=.35,stil=TOK+"kardeşini uyarır gibi, kaygılı ve içten oku:"),z("Malımın yarısı senin olsun,|gitme.","omer",stil=TOK+"kardeşine yalvarır gibi, içten ve alçak sesle oku:")],etki=[al(.06),toz(.3)],kamera=kam(1.0,1.2,8,.5,.62)),
 dict(ad="kiyamadi",kare="m08.jpg",sure=3.2,bas=.1,son=.4,gerilim=.45,soz=[z("Ayyâş (r.a.)|annesine kıyamadı.")],etki=[al(.06),toz(.3)],kamera=kam(1.5,1.6,3.2,.66,.66)),
 dict(ad="deve",video=V+"p9.mp4",sure=6,bas=.15,son=.4,gerilim=.4,soz=[z("Hz. Ömer (r.a.)|ona devesini verdi.",ara=.3),z("Şüphelenirsen|buna bin, kurtul.","omer",stil=TOK+"alçak sesle, sıkı sıkı tembihler gibi oku:")]),
 dict(ad="gidis",video=V+"p10.mp4",sure=4.5,gerilim=.65),
 dict(ad="bagladi",kare="m11b.jpg",sure=3.6,bas=.5,son=1.0,gerilim=.9,soz=[z("Yolda onu bağladılar.")],etki=[toz(.3,[9,-2])],kamera=kam(1.0,1.14,3.6,.5,.6),efekt=[[.05,"vurus",-3]]),
 dict(ad="zor",kare="m12.jpg",sure=5.5,bas=.3,son=.4,gerilim=.75,soz=[z("Mekke'de ikisi de|dininden dönmeye zorlandı,|dayanamadı.")],etki=[toz(.15)],kamera=kam(1.05,1.2,5.5,.45,.55)),
 dict(ad="tovbe",kare="m04.jpg",sure=5.5,bas=.2,son=.9,gerilim=.6,soz=[z("Müslümanlar,|“Allah onların tövbesini|kabul etmez” diyordu.")],etki=[toz(.4,[2,-5])],kamera=kam(1.35,1.5,5.5,.62,.6)),
 dict(ad="indi",kare="m14b.jpg",sure=3,bas=.5,son=.5,gerilim=.1,soz=[z("Sonra bir âyet indi.")],etki=[al(.1),toz(.5,[2,-9])],kamera=kam(1.0,1.03,3,.5,.5)),
 dict(ad="tilavet",kare="m14b.jpg",ayet_yer=920,sure=20,bas=.4,son=.9,gerilim=0,tilavet=[39,53],meal="De ki: Ey kendi aleyhlerine aşırı giden kullarım! Allah'ın rahmetinden umudunuzu kesmeyin. Allah bütün günahları bağışlar. O, çok bağışlayandır, çok merhamet edendir. (Zümer, 53)",etki=[al(.1),toz(.5,[2,-9])],kamera=kam(1.03,1.09,20,.5,.5)),
 dict(ad="yazdi",video=V+"p13.mp4",sure=5,bas=.4,son=.3,gerilim=.1,soz=[z("Hz. Ömer (r.a.)|âyeti kendi eliyle|bir sayfaya yazdı,")]),
 dict(ad="gonderdi",kare="m15.jpg",sure=3,bas=.1,son=.5,gerilim=.15,soz=[z("Hişâm'a (r.a.)|gönderdi.")],etki=[toz(.25)],kamera=kam(1.12,1.0,3,.5,.6)),
 dict(ad="okudu",kare="m16.jpg",sure=4.2,bas=.4,son=.6,gerilim=.3,soz=[z("Hişâm (r.a.) okudu,|anlayamadı.")],etki=[toz(.2,[3,-3])],kamera=kam(1.0,1.14,4.2,.5,.6)),
 dict(ad="anlat",kare="m16.jpg",sure=3.4,bas=.3,son=.9,gerilim=.15,soz=[z("Allah'ım, bunu bana anlat.","hisam")],etki=[toz(.2,[3,-3])],kamera=kam(1.45,1.6,3.4,.5,.68)),
 dict(ad="anladi",kare="m17.jpg",sure=5.5,bas=.3,son=.7,gerilim=.05,soz=[z("Sonra anladı:",ara=.3),z("Âyet onlar için inmişti.")],etki=[al(.16),toz(.45,[3,-9])],kamera=kam(1.0,1.16,5.5,.5,.5)),
 dict(ad="ayna",kare="b11.jpg",sure=4.5,bas=.2,son=.4,gerilim=.1,soz=[z("Bir sayfa,|Hz. Ömer'in (r.a.) yolunu|değiştirmişti.")],etki=[al(.08),toz(.35,[4,-8])],kamera=kam(1.0,1.08,4.5)),
 dict(ad="yola",kare="m17.jpg",sure=4.5,bas=.15,son=.5,gerilim=.15,soz=[z("Onun yazdığı sayfa da|Hişâm'ı (r.a.)|yola çıkardı.")],etki=[al(.16),toz(.45,[3,-9])],kamera=kam(1.3,1.2,4.5,.5,.45)),
 dict(ad="son",video=V+"p18.mp4",sure=8,bas=.4,son=2.4,gerilim=.2,soz=[z("Devesine bindi.",ara=.4),z("O sabah gelemeyen yolcu,|Medine'ye vardı.",stil=A+"sakin, içten ve hürmetli bir hikâye anlatıcısı erkek sesiyle, ağır ağır, son sözü alçaltarak oku:")],kaynak="Kaynak: İbn Hişâm, es-Sîre 1/474-476"),
]
yaz(4,"Kapı · 4. Bölüm: Gelmeyen",C,dict(
 ebucehil=dict(ses="Algenib",ad="Ebû Cehil",tempo=1.05,stil=A+"kalın sesli, kurnaz, tatlı dille kandıran orta yaşlı bir erkek gibi, sesini inceltmeden, alçak perdeden, yavaş oku:"),
 hisam=dict(ses="Umbriel",ad="Hişâm (r.a.)",stil=A+"kalınca, pes sesli genç bir erkek gibi, dertli ve içten dua eder gibi, fısıldamadan, alçak perdeden, ağır oku:")))
