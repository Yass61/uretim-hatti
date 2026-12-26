import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ortak import *
C=[
 dict(ad="vurus",video=V+"c1.mp4",sure=4,bas=1.3,son=.7,gerilim=.85,soz=[z("Safâ'daki evin kapısı vuruldu.")],efekt=[[.35,"kapivur",2],[.72,"kapivur",2],[1.08,"kapivur",3]]),
 dict(ad="baslik",kare="c03.jpg",sure=2.7,gerilim=.9,baslik="KAPI\n3. Bölüm · İçeridekiler",etki=[toz(.2)],kamera=kam(1.0,1.04,2.7),efekt=[[.05,"vurus",-5]]),
 dict(ad="aralik",video=V+"c2.mp4",sure=4,bas=.2,son=.4,gerilim=.7,soz=[z("İçeriden biri aralıktan baktı."),z("Korkuyla döndü.")]),
 dict(ad="geldi",kare="c03.jpg",sure=4,bas=.15,son=.4,gerilim=.85,soz=[z("Yâ Resûlallah! Ömer geldi.|Kılıcı belinde.","gozcu")],etki=[toz(.3)],kamera=kam(1.25,1.45,4,.5,.55)),
 dict(ad="icerisi",video=V+"c3.mp4",sure=5,bas=.3,son=.5,gerilim=.75,soz=[z("Neyi okuduğunu bilmiyorlardı."),z("Gördükleri yalnız kılıçtı.")]),
 dict(ad="hamza",video=V+"c4.mp4",sure=5,bas=.3,son=.2,gerilim=.8,soz=[z("Hz. Hamza (r.a.) konuştu:",ara=.35),z("İzin ver, girsin.|Hayır için geldiyse hayır buluruz.","hamza")]),
 dict(ad="kabza",kare="c06.jpg",sure=4.5,bas=.15,son=.6,gerilim=.95,soz=[z("Şer için geldiyse,|onu kendi kılıcıyla öldürürüz.","hamza")],etki=[al(.12),toz(.2)],kamera=kam(1.02,1.14,4.5)),
 dict(ad="izin",kare="f04.jpg",sure=3,bas=.3,son=.4,gerilim=.45,soz=[z("Allah Resûlü (s.a.v.)|“Ona izin verin” buyurdu.")],etki=[al(.12),toz(.2)],kamera=kam(1.35,1.42,4,.5,.45),
   sonra=[dict(oran=.60,cekim=dict(ad="surgu",kare="c08.jpg",sure=3,gerilim=.55,etki=[al(.12),toz(.2)],kamera=kam(1.02,1.1,3)))]),
 dict(ad="acildi",video=V+"c5.mp4",vson=1.95,sure=2.8,bas=1.0,son=.75,gerilim=.8,soz=[z("Kapı açıldı.")],efekt=[[.5,"kapi",0]]),
 dict(ad="karsiladi",kare="n01.jpg",sure=5,bas=.2,son=.3,gerilim=.55,soz=[z("Allah Resûlü (s.a.v.) ayağa kalktı,|onu karşıladı.")],etki=[al(.1),toz(.3)],kamera=kam(1.0,1.1,5,.5,.55)),
 dict(ad="cekti",video=V+"n2.mp4",sure=4,bas=.15,son=.3,gerilim=.8,soz=[z("Yakasından tuttu,|kuvvetle kendine çekti.")],efekt=[[1.2,"adim",4]]),
 dict(ad="diz",kare="n06.jpg",sure=5.5,bas=.35,son=.7,gerilim=.6,soz=[z("Rivayete göre|Mekke'nin çekindiği adam|dizlerinin üzerine çöktü.")],etki=[al(.08),toz(.5)],kamera=kam(1.3,1.12,5.5,.5,.6),efekt=[[.1,"vurus",-4]]),
 dict(ad="sordu",kare="n04.jpg",sure=6.5,bas=.2,son=.6,gerilim=.3,soz=[z("Niçin geldiğini sordu.",ara=.5),z("O heybetli ses,|bu kez alçaktı:")],etki=[al(.08),toz(.3)],kamera=kam(1.05,1.2,6.5,.5,.5,.45,.42)),
 dict(ad="iman",kare="n06.jpg",sure=8,bas=.5,son=1.5,gerilim=.05,soz=[z("Yâ Resûlallah…|Allah'a ve Resûlüne|iman etmeye geldim.","omer",stil=A+"gür sesli heybetli bir adamın gözleri dolmuş, titreyen, alçak ve teslim olmuş sesiyle, ağır ağır oku:")],etki=[al(.08),toz(.35,[4,-8])],kamera=kam(1.4,1.65,8,.5,.6)),
 dict(ad="gogus",kare="n07.jpg",sure=11,bas=.3,son=.9,gerilim=.1,soz=[z("Allah Resûlü (s.a.v.)|elini üç kez|onun göğsüne vurdu,|dua etti:",ara=.35),z("“Allah'ım, içindeki kini çıkar,|yerine iman koy.”",stil=A+"dua eden, yumuşak, hürmetli ve içten bir hikâye anlatıcısı erkek sesiyle, ağır ağır oku:")],etki=[al(.16),toz(.4,[3,-9])],kamera=kam(1.62,1.8,11,.52,.51)),
 dict(ad="tekbir",video=V+"c8.mp4",sure=4.2,bas=.35,son=.5,gerilim=.7,soz=[z("Allah Resûlü (s.a.v.)|tekbir getirdi.")],efekt=[[.05,"vurus",-3]]),
 dict(ad="anladi",video=V+"d1.mp4",vson=3.4,sure=6,bas=.1,son=.7,gerilim=.45,soz=[z("Evdekiler o tekbirden anladı:"),z("Hz. Ömer (r.a.)|Müslüman olmuştu.")]),
 dict(ad="hak",kare="d02.jpg",sure=9,bas=.3,son=.5,gerilim=.35,soz=[z("Rivayete göre|hemen ardından sordu:",ara=.3),z("Yâ Resûlallah,|ölsek de yaşasak da|hak üzere değil miyiz?","omer",stil=A+"kalın, tok, göğüsten gelen pes sesli, heybetli bir adam gibi, hürmetle ve kararlı, sesini hiç yükseltmeden, alçak perdeden oku:")],etki=[al(.12),toz(.3)],kamera=kam(1.0,1.16,9,.5,.5)),
 dict(ad="evet",kare="f04.jpg",sure=4.5,bas=.2,son=.4,gerilim=.3,soz=[z("“Evet, hak üzeresiniz”|buyurdu.")],etki=[al(.12),toz(.3)],kamera=kam(1.35,1.45,5,.5,.42)),
 dict(ad="nicin",kare="d02.jpg",sure=4,bas=.15,son=.6,gerilim=.6,soz=[z("Öyleyse|niçin gizleniyoruz?","omer",stil=A+"kalın, tok, göğüsten gelen pes sesli, heybetli bir adam gibi, hürmetle ve kararlı, sesini hiç yükseltmeden, alçak perdeden oku:")],etki=[al(.12),toz(.3)],kamera=kam(1.5,1.62,4,.5,.55)),
 dict(ad="saflar",video=V+"d3.mp4",sure=5,bas=.4,son=.5,gerilim=.8,soz=[z("İki saf hâlinde çıktılar."),z("Birinin başında Hz. Hamza (r.a.),|birinin başında o.")]),
 dict(ad="son",video=V+"d4.mp4",sure=6,bas=.5,son=2.4,gerilim=.5,soz=[z("Öldürmek için geldiği kapıdan,|kardeş olarak çıktı.",stil=A+"sakin, içten ve hürmetli bir hikâye anlatıcısı erkek sesiyle, ağır ağır, son sözü alçaltarak oku:")],kaynak="Kaynak: İbn Hişâm, Sîre; Ebû Nuaym, Hilye; İbn Abdilber, İstîâb"),
]
yaz(3,"Kapı · 3. Bölüm: İçeridekiler",C,dict(
 gozcu=dict(ses="Zubenelgenubi",ad="",stil=A+"kapıdan korkuyla dönen, nefes nefese genç bir adam gibi, telaşlı ama hürmetli oku:"),
 hamza=dict(ses="Algenib",ad="Hz. Hamza (r.a.)",tempo=1.08,stil=A+"korkusuz, kalın sesli, çok güçlü bir savaşçı gibi, sakin ve tok oku:")))
