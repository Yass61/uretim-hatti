"""Kapı 5-12 kurgusu. python3 anime/tarif/kapi5_12.py  → anime/kapi-5..12-film.json
Kural: Hz. Ömer (r.a.) seslendirilmez, sözünü anlatıcı aktarır; diğerleri kendi sesiyle."""
import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from ortak import *
import json
toz=lambda g=.25,h=(4,-5):{"tur":"toz","n":30,"guc":g,"hiz":list(h)}
al=lambda g=.1:{"tur":"alev","guc":g}
SAKIN=A+"sakin, içten ve hürmetli bir hikâye anlatıcısı erkek sesiyle, ağır ağır, son sözü alçaltarak oku:"
SOZ=A+"sakin, tok ve kararlı bir hikâye anlatıcısı erkek sesiyle, söylenen sözü aktarır gibi oku:"
NEBI=A+"yumuşak, çok hürmetli ve içten bir hikâye anlatıcısı erkek sesiyle, ağır ağır oku:"
def k(ad,kare,soz,a=1.0,b=1.12,x=.5,y=.5,ger=.4,bas=.25,son=.5,e=None,**f):
    s=max(2.8,round(sum(len(q["metin"]) for q in soz)/12.5+.3*len(soz)+bas+son,1))
    return dict(ad=ad,kare=kare+".jpg",sure=s,bas=bas,son=son,gerilim=ger,soz=soz,etki=[toz()] if e is None else e,kamera=kam(a,b,s,x,y),**f)
def v(ad,klip,soz,sure=4,ger=.5,bas=.3,son=.5,**f): return dict(ad=ad,video=V+klip+".mp4",sure=sure,bas=bas,son=son,gerilim=ger,soz=soz,**f)
def bas(n,kare,t): return dict(ad="baslik",kare=kare+".jpg",sure=2.8,gerilim=.7,baslik=f"KAPI\n{n}. Bölüm · {t}",etki=[toz()],kamera=kam(1.0,1.05,2.8),efekt=[[.05,"vurus",-6]])
def til(kare,s,ay,meal,yer=960): return dict(ad="tilavet",kare=kare+".jpg",ayet_yer=yer,sure=12,bas=.4,son=.9,gerilim=0,tilavet=[s,ay],meal=meal,etki=[toz(.4,(3,-8))],kamera=kam(1.02,1.14,14))
KISI=dict(
 ebubekir=dict(ses="Charon",ad="Hz. Ebû Bekir (r.a.)",stil=A+"yumuşak ama sağlam, sakin ve içten, olgun bir adam gibi, ağır oku:"),
 hurmuzan=dict(ses="Orus",ad="Hürmüzan",stil=A+"mağrur, şaşırmış bir kumandan gibi, tok sesle oku:"),
 biri=dict(ses="Algenib",ad="Bir Müslüman",stil=A+"sakin, emin, sade bir adam gibi oku:"),
 sikayetci=dict(ses="Rasalgethi",ad="Şikâyetçi",stil=A+"yoksul ama hakkını arayan, sesi hafif titreyen bir adam gibi oku:"),
 amr=dict(ses="Schedar",ad="Amr bin Âs (r.a.)",stil=A+"tecrübeli, ölçülü ve ikna etmeye çalışan bir yönetici gibi oku:"),
 cadir=dict(ses="Gacrux",ad="Çadırdakiler",stil=A+"yorgun, güçsüz yaşlı bir kadın gibi, alçak sesle oku:"),
 ubeyde=dict(ses="Sadaltager",ad="Ebû Ubeyde (r.a.)",stil=A+"saygılı ama açık sözlü bir komutan gibi, tok sesle oku:"),
 avf=dict(ses="Iapetus",ad="Abdurrahman bin Avf (r.a.)",stil=A+"sakin, güven veren bir adam gibi oku:"),
 huzeyfe=dict(ses="Algieba",ad="Huzeyfe (r.a.)",stil=A+"bir sırrı taşıyan, ağırbaşlı, alçak sesli bir adam gibi, ağır oku:"),
 aise=dict(ses="Vindemiatrix",ad="Hz. Âişe (r.anhâ)",stil=A+"ağlamaklı ama vakur, hürmetli bir kadın gibi, alçak sesle, ağır oku:"),
 abdullah=dict(ses="Umbriel",ad="Abdullah (r.a.)",stil=A+"hüzünlü, hürmetli genç bir adam gibi, alçak sesle oku:"))
B={}
B[5]=("Bu Bir Fetih mi?",[
 k("kabe","r01",[z("Kâbe'yi ziyarete|gelmişlerdi.",ara=.4),z("Mekke'nin kapısından|döndüler.")],1.0,1.14,.5,.4),
 bas(5,"r01","Bu Bir Fetih mi?"),
 k("hudeybiye","r02",[z("Müslümanlar,|Allah Resûlü (s.a.v.) ile birlikte|Hudeybiye'ye kadar gelmişti.",ara=.4),z("Savaş için değil,|ziyaret için.")]),
 k("izin","r03",[z("Mekkeliler|izin vermedi.")],1.05,1.18,ger=.75,efekt=[[.05,"vurus",-8]]),
 k("baris","r04",[z("Bir barış yapıldı.",ara=.4),z("Şartlarından biri ağırdı:",ara=.3),z("Bu yıl Kâbe'yi görmeden|döneceklerdi.")],1.0,1.18,.5,.6),
 v("yuru","r05k",[z("Hz. Ömer (r.a.),|Allah Resûlü'ne (s.a.v.)|geldi.")],ger=.7),
 k("soru","r06",[z("“Biz hak üzere değil miyiz?",ara=.45,stil=SOZ),z("Öyleyse dinimizde bu eksikliği|niçin kabul edelim?”",stil=SOZ)],1.0,1.2,.5,.45,ger=.7),
 k("cevap","r06b",[z("Allah Resûlü (s.a.v.)|şöyle buyurdu:",ara=.3),z("“Ben Allah'ın Resûlüyüm.|O'na karşı gelmem.|Yardımcım O'dur.”",stil=NEBI)],1.0,1.2,.5,.5,ger=.15),
 k("aynisoru","r08b",[z("Hz. Ömer (r.a.) aynı soruyu|Hz. Ebû Bekir'e (r.a.) de sordu.")]),
 k("sadik","r08b",[z("O, Allah'ın Resûlüdür.|Rabbine karşı gelmez.","ebubekir",ara=.4),z("O'nun yolundan ayrılma.|Vallahi O, hak üzeredir.","ebubekir")],1.25,1.42,.66,.45,ger=.2),
 k("gece","r09",[z("Dönüş yolunda, gece,|Hz. Ömer (r.a.)|Allah Resûlü'ne (s.a.v.)|bir şey sordu.",ara=.5),z("Cevap gelmedi.")],1.0,1.12,ger=.5),
 k("uc","r10b",[z("Bir daha sordu.",ara=.6),z("Bir daha.",ara=.6),z("Üçünde de|cevap yoktu.")],1.0,1.22,ger=.7,son=.7),
 v("one","r11k",[z("Devesini öne sürdü.")],ger=.7),
 k("korku","r11",[z("Hakkında âyet inecek diye|korkuyordu.",ara=.5),z("Arkadan biri|ona seslendi.")],1.15,1.4,.5,.55,ger=.85),
 k("sure","r12",[z("Allah Resûlü (s.a.v.)|şöyle buyurdu:",ara=.3),z("“Bu gece bana bir sûre indi.",ara=.3,stil=NEBI),z("Onu, üzerine güneş doğan|her şeyden çok severim.”",stil=NEBI)],1.0,1.05,ger=.05),
 til("r12",48,1,"Şüphesiz biz sana apaçık bir fetih verdik. (Fetih, 1)"),
 k("fetihmi","r14",[z("Hz. Ömer (r.a.) sordu:|“Bu bir fetih mi?”",stil=SOZ)],1.0,1.1,ger=.1),
 k("evet","r12",[z("Allah Resûlü (s.a.v.),|“Evet” buyurdu.",stil=NEBI)],1.14,1.22,ger=.05,son=.8),
 k("yatisti","r15b",[z("Gönlü yatıştı.")],1.0,1.1,ger=.05),
 v("son","r14k",[z("Onun eksiklik sandığına,|Allah fetih demişti.",stil=SAKIN)],5,ger=.1,son=2.0,kaynak="Kaynak: Buhârî 2731, 3182, 4833")],["ebubekir"])
B[6]=("Ayakları Taşımadı",[
 v("olmedi","s01k",[z("“Allah Resûlü (s.a.v.)|ölmedi!”",ara=.4,stil=SOZ)],4,ger=.8,son=.8),
 k("soyleyen","s01b",[z("Medine'de bunu söyleyen,|Hz. Ömer'di (r.a.).")],1.2,1.35,.5,.42,ger=.7),
 bas(6,"s02b","Ayakları Taşımadı"),
 k("haber","s03",[z("Vefat haberi gelmişti.",ara=.4),z("Hz. Ömer (r.a.)|inanmıyordu:",ara=.3),z("“Allah O'nu elbette|geri gönderecek!”",stil=SOZ)],ger=.6),
 v("at","s04k",[z("Hz. Ebû Bekir (r.a.)|atıyla yetişti.")],ger=.7),
 k("oda","s05b",[z("Kimseyle konuşmadan|kızı Hz. Âişe'nin (r.anhâ)|odasına girdi.")],1.0,1.2,.5,.55,ger=.3,e=[al(.06)]),
 k("ortulu","s05b",[z("Allah Resûlü'nün (s.a.v.)|üzeri örtülüydü.",ara=.5,stil=NEBI),z("Eğildi, O'nu öptü,|ağladı.",stil=NEBI)],1.35,1.5,.5,.58,ger=.05,son=.8,e=[al(.06)]),
 k("anam","s06",[z("Anam babam|sana feda olsun.","ebubekir",ara=.5),z("Hayatında da güzeldin,|vefatında da güzelsin.","ebubekir")],1.0,1.14,ger=.05,son=.9,e=[al(.06)]),
 k("cikti","s07b",[z("Sonra dışarı çıktı.",ara=.4),z("Hz. Ömer (r.a.)|hâlâ konuşuyordu.")],1.0,1.1,ger=.4),
 k("otur","s07b",[z("Otur, ey Ömer.","ebubekir")],1.35,1.45,.4,.5,ger=.4),
 k("dondu","s08",[z("Oturmadı.",ara=.5),z("İnsanlar Hz. Ebû Bekir'e (r.a.)|döndü.")],1.0,1.08,ger=.35),
 k("hutbe","s08",[z("Kim Muhammed'e (s.a.v.)|kulluk ediyorsa bilsin:|O öldü.","ebubekir",ara=.7),z("Kim Allah'a kulluk ediyorsa bilsin:|Allah diridir, ölmez.","ebubekir")],1.15,1.35,.5,.45,ger=.2,son=.8),
 k("okudu","s09",[z("Ve bir âyet okudu.")],1.0,1.04,ger=.05),
 til("s09",3,144,"Muhammed ancak bir peygamberdir. Ondan önce de peygamberler gelip geçti. O ölür ya da öldürülürse, gerisin geriye mi döneceksiniz? Kim geri dönerse Allah'a hiçbir zarar veremez. Allah, şükredenleri mükâfatlandıracaktır. (Âl-i İmrân, 144)",560),
 k("sanki","s03",[z("Sanki bu âyeti|ilk kez duyuyorlardı.")],1.25,1.35,ger=.1),
 k("anladi","s02b",[z("Hz. Ömer (r.a.)|o an anladı.")],1.1,1.2,ger=.2,son=.8),
 k("cokdu","s10b",[z("Ayakları onu taşımadı.",ara=.7),z("Yere çöktü.",stil=SAKIN)],1.0,1.18,.5,.6,ger=.2,son=1.0,efekt=[[.1,"vurus",-8]]),
 k("son","s11",[],1.0,1.12,ger=.1,son=2.2,kaynak="Kaynak: Buhârî 1241, 3667, 4454")],["ebubekir"])
B[7]=("Muhafız",[
 k("kayip","t01",[z("Kralınız kaybolmuş.","hurmuzan")],1.0,1.12,ger=.5,son=.8),
 bas(7,"t02","Muhafız"),
 v("esir","t03k",[z("Hürmüzan, İran'ın|kumandanlarındandı.")],ger=.5),
 k("esir2","t03b",[z("Savaşta esir düşmüştü.",ara=.35),z("Halifenin karşısına çıkarılmak için|Medine'ye getirildi.")],1.15,1.3,.5,.42),
 k("ev","t04",[z("Ama halife|evinde yoktu.")],1.0,1.12,ger=.4),
 k("mescid","t05",[z("Mescide baktılar.",ara=.5),z("Hz. Ömer (r.a.)|üst giysisini yastık yapmış,|uyuyordu.")],1.0,1.3,.95,.62,ger=.15),
 k("bumu","t06b",[z("Kralınız bu mu?","hurmuzan",ara=.6),z("Kapıcısı, muhafızı|yok mu?","hurmuzan")],1.0,1.14,ger=.35),
 k("korur","t07",[z("Onu Allah korur.","biri")],1.0,1.1,ger=.1,son=.8),
 k("huzurlu","t06b",[z("İşte huzurlu kral|budur.","hurmuzan")],1.4,1.55,.5,.5,ger=.1,son=.7),
 k("enes","t08b",[z("Herkes onun huzurunu|görüyordu.",ara=.5),z("Bir gün genç Enes (r.a.)|başka bir şey duydu.")],1.0,1.18,.5,.6,ger=.5),
 v("bahce","t09k",[z("Hz. Ömer (r.a.)|bir bahçeye girmişti.")],ger=.4,vson=2.5),
 k("yalniz","t09",[z("Yalnızdı.",ara=.4),z("Duvarın arkasında|Enes'in (r.a.) olduğunu|bilmiyordu.",ara=.4),z("Kendi kendine|konuşuyordu:")],1.1,1.25,.5,.5,ger=.5),
 k("soz","t10b",[z("“Hattâb'ın oğlu Ömer,|müminlerin emiri,|öyle mi?",ara=.6,stil=SOZ),z("Vallahi, ya Allah'tan korkarsın|ya da O sana azap eder.”",stil=SOZ)],1.0,1.2,ger=.65,son=.9),
 k("aramisti","t07",[z("Hürmüzan kapıda|bir muhafız aramıştı.")],1.1,1.2,ger=.2,son=.7),
 k("son","t09",[z("Muhafız,|içerideydi.",stil=SAKIN)],1.4,1.65,.5,.5,ger=.1,bas=.5,son=2.4,kaynak="Kaynak: İbn Sa'd, Tabakât")],["hurmuzan","biri"])
B[8]=("Yüz Kırbacın Hesabı",[
 v("kalkti","u01k",[z("Koca kalabalıkta|tek bir kişi ayağa kalktı.")],4,ger=.6),
 bas(8,"u02","Yüz Kırbacın Hesabı"),
 k("hac","u02",[z("Hac zamanıydı.")],1.05,1.12),
 k("hutbe","u03b",[z("Hz. Ömer (r.a.)|valilerini toplamış,|halkın önünde konuşuyordu:",ara=.3),z("“Onları sizi dövsünler,|malınızı alsınlar diye|göndermedim.",ara=.4,stil=SOZ),z("Kime haksızlık yapıldıysa|kalksın.”",stil=SOZ)],1.0,1.25,.5,.45,ger=.45),
 k("oyalniz","u01",[z("Yalnız o kalktı.")],1.4,1.55,.5,.5,ger=.5),
 k("sikayet","u04b",[z("Ey müminlerin emiri!","sikayetci",ara=.4),z("Valin bana|yüz kırbaç vurdu.","sikayetci")],1.0,1.14,ger=.6),
 k("kirbac","u05",[z("Hz. Ömer (r.a.) valiye,|“Onu niçin dövdün?” dedi.",stil=SOZ)],1.0,1.16,ger=.7,efekt=[[.05,"vurus",-8]]),
 k("hakki","u07b",[z("Sonra şikâyetçiye döndü:|“Kalk, hakkını ondan al.”",stil=SOZ)],1.0,1.12,ger=.7),
 k("vali","u06",[z("Vali, vurduğu yüz kırbacın|karşılığını|herkesin önünde görecekti.")],1.0,1.14,ger=.75),
 k("araya","u08b",[z("Mısır valisi|Amr bin Âs (r.a.)|araya girdi.")],1.0,1.08,ger=.5),
 k("ardi","u08b",[z("Bunu yaparsan|ardı gelir.","amr",ara=.35),z("Senden sonra da|âdet olur.","amr")],1.25,1.35,.35,.45,ger=.5),
 k("geri","u03b",[z("Hz. Ömer (r.a.)|geri adım atmadı:",ara=.3),z("“Allah Resûlü (s.a.v.),|kendisinden bile hak alınmasına|izin verirdi.",ara=.5,stil=SOZ),z("Ben mi izin vermeyeceğim?”",stil=SOZ)],1.3,1.5,.5,.42,ger=.4),
 k("razi","u08b",[z("Öyleyse bırak,|onu razı edelim.","amr")],1.35,1.42,.35,.45,ger=.3),
 k("altin","u09",[z("Hz. Ömer (r.a.)|buna izin verdi.",ara=.4),z("Şikâyetçi, iki yüz altına|razı oldu.",ara=.5),z("Her kırbaç için|iki altın.")],1.0,1.2,.5,.55,ger=.2),
 v("son","u10k",[z("Yüz kırbacın biri bile|hesaptan düşmedi.",stil=SAKIN)],5,ger=.1,son=2.0,kaynak="Kaynak: İbn Sa'd, Tabakât; Ebû Dâvûd 4537")],["sikayetci","amr"])
B[9]=("Sırtındaki Çuval",[
 v("cuval","w01k",[z("Halifenin sırtında|iki çuval vardı.")],4,ger=.4),
 bas(9,"w02","Sırtındaki Çuval"),
 k("kurak","w02",[z("Aylardır|yağmur yağmıyordu.",ara=.4),z("Toprak kül rengine|dönmüştü.")],1.05,1.18,ger=.5),
 k("aclar","w03",[z("Binlerce aç insan|Medine'ye sığınmıştı.")],1.0,1.14,ger=.5),
 v("nobet","w04k",[z("Ebû Hüreyre (r.a.)|yolda onu gördü.")],ger=.35),
 k("nobet2","w04",[z("Yükü nöbetleşe|taşıdılar.",ara=.4),z("Şehrin dışında|yirmi kadar çadıra vardılar.")],1.15,1.28,.5,.45,ger=.35),
 k("cadir","w06b",[z("Hz. Ömer (r.a.) sordu:|“Sizi buraya ne getirdi?”",stil=SOZ)],1.0,1.14,ger=.4),
 k("kitlik","w05",[z("Kıtlık getirdi.","cadir")],1.1,1.2,ger=.4,son=.9),
 k("deri","w07",[z("Bir deri çıkarıp|gösterdiler.",ara=.4),z("Ölmüş hayvanın derisiydi.",ara=.4),z("Onu kızartıp|yiyorlardı.")],1.0,1.18,ger=.6,son=.8,e=[al(.12)]),
 v("pisirir","w08k",[z("Hz. Ömer (r.a.)|üst giysisini attı.")],ger=.2),
 k("doyana","w08b",[z("Onlar doyana kadar|yemek pişirdi.")],1.15,1.28,.5,.6,ger=.15,e=[al(.14)]),
 k("kase","w09",[],1.0,1.1,ger=.05,son=1.6,e=[al(.1)]),
 k("et","w10",[z("Başkalarına yemek pişiren halife,|kendisi et yemiyordu.",ara=.45),z("Yemin etmişti:|Halk bolluğa kavuşana kadar|et de tereyağı da yoktu.")],1.0,1.2,.5,.6,ger=.2,e=[al(.08)]),
 k("karin","w11",[z("Bir gün karnı guruldadı.",ara=.4),z("Parmağıyla|karnına vurdu:")],1.0,1.12,ger=.2),
 k("gurulda","w11",[z("“İstediğin kadar gurulda.",ara=.5,stil=SOZ),z("Halk rahatlayana kadar|sana zeytinyağından|başkası yok.”",stil=SAKIN)],1.25,1.45,.5,.52,ger=.1,son=2.4,kaynak="Kaynak: İbn Sa'd, Tabakât")],["cadir"])
B[10]=("Kaderden Kadere",[
 k("kacis","x01",[z("Allah'ın kaderinden mi|kaçıyorsun?","ubeyde")],1.0,1.12,ger=.6,son=.8),
 bas(10,"x02","Kaderden Kadere"),
 k("kim","x06",[z("Soruyu soran,|Şam ordusunun komutanıydı.",ara=.4),z("Sorduğu kişi,|halife Hz. Ömer'di (r.a.).")],1.0,1.12),
 v("yol","x03k",[z("Hz. Ömer (r.a.)|Şam'a gidiyordu.")],ger=.35),
 k("haber","x04b",[z("Yolda haber geldi:")],1.0,1.14,ger=.7),
 k("veba","x02",[z("Şam'da veba vardı.")],1.15,1.35,.5,.4,ger=.8,efekt=[[.05,"vurus",-8]]),
 k("danis","x05b",[z("Yanındakilere danıştı|ve kararını verdi.",ara=.4),z("Sabah döneceklerdi.")],1.0,1.14,ger=.5,e=[al(.08)]),
 k("iste","x06",[z("Ebû Ubeyde (r.a.)|işte bu kararı|soruyordu.")],1.25,1.35,.64,.45,ger=.5),
 k("evet","x01",[z("Hz. Ömer (r.a.),|“Evet” dedi.",ara=.5,stil=SOZ),z("“Allah'ın kaderinden,|yine Allah'ın kaderine|kaçıyoruz.”",stil=SOZ)],1.2,1.35,.38,.45,ger=.25,son=.8),
 k("vadi","x07",[z("Sonra bir örnek verdi:",ara=.35),z("“Develerini bir vadiye indirsen,|bir yanı yeşil,|bir yanı kurak olsa…",ara=.5,stil=SOZ),z("Hangisinde otlatsan,|Allah'ın kaderi değil mi?”",stil=SOZ)],1.0,1.12,ger=.15,son=.8),
 k("avf","x08b",[z("O sırada|Abdurrahman bin Avf (r.a.)|geldi.",ara=.35),z("Bu konuşmada yoktu.")],1.0,1.14,ger=.35),
 k("bilgim","x08b",[z("Bu konuda|bir bildiğim var.","avf",ara=.35),z("Allah Resûlü'nden (s.a.v.)|duydum.","avf")],1.35,1.45,.5,.5,ger=.3),
 k("hadis","x09",[z("Allah Resûlü (s.a.v.)|şöyle buyurmuştu:",ara=.35),z("“Bir yerde veba olduğunu duyarsanız|oraya girmeyin.",ara=.5,stil=NEBI),z("Bulunduğunuz yerde çıkarsa,|ondan kaçmak için|oradan ayrılmayın.”",stil=NEBI)],1.0,1.15,ger=.1,son=.8),
 k("hamd","x11b",[z("Hz. Ömer (r.a.)|Allah'a hamdetti.")],1.0,1.1,ger=.05,son=.7),
 v("son","x10k",[z("Ve Şam'ın kapısına varmadan|geri döndü.",stil=SAKIN)],5,ger=.1,son=2.0,kaynak="Kaynak: Buhârî 5729")],["ubeyde","avf"])
B[11]=("Kırılacak Kapı",[
 k("halka","y01b",[z("Hz. Ömer (r.a.)|yanındakilere bir şey sordu.",ara=.4),z("Cevabı yalnız|Huzeyfe (r.a.) biliyordu.")],1.0,1.14,ger=.5,e=[al(.12)]),
 bas(11,"y02","Kırılacak Kapı"),
 v("deniz","y03k",[z("Allah Resûlü (s.a.v.),|ileride deniz gibi dalgalanacak")],4,ger=.8,son=.1),
 k("kargasa","y03",[z("büyük bir kargaşayı|haber vermişti.",ara=.4),z("Hz. Ömer (r.a.)|onu soruyordu.")],1.1,1.25,ger=.8,e=[]),
 k("zarar","y04",[z("Ondan sana|bir zarar yok.","huzeyfe",ara=.5),z("Seninle onun arasında|kapalı bir kapı var.","huzeyfe")],1.0,1.14,ger=.4,son=.7,e=[al(.12)]),
 k("acilacak","y02",[z("Hz. Ömer (r.a.) sordu:|“O kapı açılacak mı,|kırılacak mı?”",stil=SOZ)],1.1,1.3,.5,.5,ger=.65,son=.7),
 k("kirilacak","y05",[z("Kırılacak.","huzeyfe")],1.2,1.35,.5,.5,ger=.9,bas=.5,son=1.0,efekt=[[.05,"vurus",0]]),
 k("kapanmaz","y04",[z("Hz. Ömer (r.a.),|“Öyleyse bir daha|hiç kapanmaz” dedi.",stil=SOZ)],1.3,1.42,.4,.45,ger=.6,son=.8,e=[al(.12)]),
 k("sordular","y08",[z("Sonradan Huzeyfe'ye (r.a.)|sordular:",ara=.3),z("“Hz. Ömer (r.a.)|o kapıyı biliyor muydu?”")],1.0,1.14,ger=.4),
 v("gece","y07k",[z("Evet. Yarından önce|gecenin geleceğini|bildiği gibi.","huzeyfe")],5,ger=.4,son=.7),
 k("cekindi","y08",[z("Kapının kim olduğunu|sormaya çekindiler.",ara=.5),z("Sonunda biri sordu.")],1.25,1.4,.5,.5,ger=.6,son=.7),
 k("kapi","y09",[z("Kapı, Ömer'dir.","huzeyfe")],1.0,1.1,ger=.3,bas=.9,son=1.3,efekt=[[.05,"vurus",-3]]),
 v("son","y09k",[z("Hz. Ömer (r.a.)|kendi sonunu sormuştu.",ara=.5,stil=SAKIN),z("Ve cevabı anlamıştı.",stil=SAKIN)],6,ger=.1,son=2.2,kaynak="Kaynak: Buhârî 525")],["huzeyfe"])
B[12]=("İzin",[
 k("namaz","z01",[z("Sabah namazında|tekbir getirdi.",ara=.7),z("Sonra sesi kesildi.")],1.0,1.12,ger=.5,son=.8,e=[al(.08)]),
 bas(12,"z02","İzin"),
 v("fitil","z02k",[],2,ger=.5,bas=.1,son=.1,vson=2.1),
 k("hancer","z01",[z("Hz. Ömer (r.a.) namazda|hançerlenmişti.")],1.3,1.45,.5,.5,ger=.6,son=.8,e=[]),
 k("yara","z03",[z("Yarası ağırdı.",ara=.5),z("Bir isteği kalmıştı:|iki arkadaşının yanına|defnedilmek.")],1.0,1.14,ger=.25,e=[al(.06)]),
 k("arkadas","s05b",[z("İki arkadaşı,|Allah Resûlü (s.a.v.)|ve Hz. Ebû Bekir'di (r.a.).",ara=.4),z("Hz. Âişe'nin (r.anhâ) odasında|yatıyorlardı.")],1.0,1.2,.5,.55,ger=.1,e=[al(.06)]),
 k("gonder","z03",[z("Oğlu Abdullah'ı (r.a.)|Hz. Âişe'ye (r.anhâ) gönderdi:",ara=.35),z("“‘Müminlerin emiri’ deme,|bugün emir değilim.",ara=.45,stil=SAKIN),z("‘Ömer izin istiyor’ de.”",stil=SAKIN)],1.25,1.4,.5,.5,ger=.15,e=[al(.06)]),
 v("abdullah","z04k",[],3,ger=.4,son=.3),
 k("agliyor","s05b",[z("Hz. Âişe (r.anhâ)|ağlıyordu.")],1.2,1.28,.5,.55,ger=.1,e=[al(.06)]),
 k("tercih","s05b",[z("Orayı kendim için|istiyordum.","aise",ara=.6),z("Bugün onu|kendime tercih ediyorum.","aise")],1.35,1.55,.5,.57,ger=.05,son=.9,e=[al(.06)]),
 k("haber","z03",[z("Abdullah (r.a.)|izin haberini getirdi.",ara=.4),z("Hz. Ömer (r.a.)|Allah'a hamdetti:",ara=.3),z("“Benim için bundan önemli|bir şey yoktu.",stil=SAKIN)],1.1,1.2,.5,.5,ger=.1,e=[al(.06)]),
 k("yeniden","z07",[z("Ölünce beni oraya götür,|yeniden izin iste.",ara=.45,stil=SAKIN),z("Vermezse, Müslümanların|mezarlığına götür.”",stil=SAKIN)],1.0,1.12,ger=.1,son=.8),
 k("vefat","z06",[z("Vefat etti.",stil=SAKIN)],1.0,1.08,ger=.05,bas=.8,son=1.2,e=[toz(.3,(2,-5))]),
 k("kirildi","y06",[z("Huzeyfe'nin (r.a.)|haber verdiği kapı|kırılmıştı.")],1.0,1.14,ger=.6,son=.8,efekt=[[.05,"vurus",-4]]),
 v("tasidi","z08k",[z("Onu taşıdılar.",ara=.4),z("Abdullah (r.a.)|selam verdi.")],5,ger=.1),
 k("istiyor","s05b",[z("Hattâb'ın oğlu Ömer|izin istiyor.","abdullah")],1.05,1.15,.5,.55,ger=.1,son=1.0,e=[al(.06)]),
 k("iceri","z11",[z("Onu içeri alın.","aise")],1.0,1.1,.5,.55,ger=.05,son=1.0,e=[al(.08)]),
 k("kapi1","c08",[z("Bir gün bir kapıya|kılıcıyla gelmişti.",ara=.4),z("Allah Resûlü (s.a.v.)|“Ona izin verin” buyurmuştu.",stil=NEBI)],1.0,1.14,ger=.1,e=[al(.1)]),
 k("kapi2","z10b",[z("Yıllar sonra|bir bahçe kapısına geldi.",ara=.4),z("Allah Resûlü (s.a.v.)|“Ona izin ver|ve onu cennetle müjdele” buyurdu.",stil=NEBI)],1.0,1.14,ger=.05),
 k("kapi3","z11",[z("Son kapıda|izni kendisi istedi.",stil=SAKIN)],1.15,1.3,.5,.55,ger=.05,son=.8,e=[al(.08)]),
 v("son","z11k",[z("Ve iki arkadaşının yanına|defnedildi.",stil=SAKIN)],6,ger=.05,son=2.8,kaynak="Kaynak: İbn Hişâm; Buhârî 3695, 3700")],["aise","abdullah"])
if __name__=="__main__":
    for n,(t,C,s) in B.items(): yaz(n,f"Kapı · {n}. Bölüm: {t}",C,{q:KISI[q] for q in s})
