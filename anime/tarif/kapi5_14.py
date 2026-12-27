"""Kapı 5-14 kurgusu. python3 anime/tarif/kapi5_14.py  → anime/kapi-5..14-film.json
Kural: tek ses, bütün sözleri anlatıcı aktarır (Yasin 27.12.2026)."""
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
 k("sadik","r08b",[z("Aldığı cevap aynıydı:",ara=.3),z("“O, Allah'ın Resûlüdür.|Rabbine karşı gelmez.",ara=.4,stil=SOZ),z("O'nun yolundan ayrılma.|Vallahi O, hak üzeredir.”",stil=SOZ)],1.25,1.42,.66,.45,ger=.2),
 k("gece","r09",[z("Dönüş yolunda, gece,|Hz. Ömer (r.a.)|Allah Resûlü'ne (s.a.v.)|bir şey sordu.",ara=.5),z("Cevap gelmedi.")],1.0,1.12,ger=.5),
 k("uc","r10b",[z("Bir daha sordu.",ara=.6),z("Bir daha.",ara=.6),z("Üçünde de|cevap yoktu.")],1.0,1.22,ger=.7,son=.7),
 v("one","r11k",[z("Devesini öne sürdü.")],ger=.7),
 k("korku","r11",[z("Hakkında âyet inecek diye|korkuyordu.",ara=.5),z("Arkadan biri|ona seslendi.")],1.15,1.4,.5,.55,ger=.85),
 k("sure","r12",[z("Allah Resûlü (s.a.v.)|şöyle buyurdu:",ara=.3),z("“Bu gece bana bir sûre indi.",ara=.3,stil=NEBI),z("Onu, üzerine güneş doğan|her şeyden çok severim.”",stil=NEBI)],1.0,1.05,ger=.05),
 til("r12",48,1,"Şüphesiz biz sana apaçık bir fetih verdik. (Fetih, 1)"),
 k("fetihmi","r14",[z("Hz. Ömer (r.a.) sordu:|“Bu bir fetih mi?”",stil=SOZ)],1.0,1.1,ger=.1),
 k("evet","r12",[z("Allah Resûlü (s.a.v.),|“Evet” buyurdu.",stil=NEBI)],1.14,1.22,ger=.05,son=.8),
 k("yatisti","r15b",[z("Gönlü yatıştı.")],1.0,1.1,ger=.05),
 v("son","r14k",[z("Onun eksiklik sandığına,|Allah fetih demişti.",stil=SAKIN)],5,ger=.1,son=2.0,kaynak="Kaynak: Buhârî 2731, 3182, 4833")])
B[6]=("Müjde",[
 k("uc","z10b",[z("Bir bahçe kapısına|üç kişi geldi.",ara=.5),z("Üçü de|cennetle müjdelendi.")],1.0,1.14,ger=.3,son=.7),
 bas(6,"z10b","Müjde"),
 k("ebumusa","q01",[z("O gün Ebû Mûsâ (r.a.),|Allah Resûlü'nün (s.a.v.)|yanından ayrılmamaya|karar vermişti.",ara=.5),z("Onu bir bahçede buldu.",ara=.35),z("Kapıya oturdu:|“Bugün O'nun kapıcısı|ben olacağım.”",stil=SOZ)],1.0,1.18,.5,.55,ger=.2),
 k("kuyu","q02",[z("Allah Resûlü (s.a.v.)|içeride, bir kuyunun|kenarında oturuyordu.",stil=NEBI)],1.0,1.12,ger=.05),
 k("itildi","q03b",[z("Kapı itildi.",ara=.5),z("Gelen,|Hz. Ebû Bekir'di (r.a.).")],1.0,1.14,ger=.45,efekt=[[.1,"kapi",-8]]),
 k("mujde1","q02",[z("Ebû Mûsâ (r.a.) haber verdi.|Allah Resûlü (s.a.v.)|şöyle buyurdu:",ara=.35),z("“İzin ver|ve onu cennetle müjdele.”",stil=NEBI)],1.12,1.24,ger=.05,son=.7),
 k("girdi","q04",[z("Hz. Ebû Bekir (r.a.) girdi,|O'nun sağına oturdu.")],1.0,1.1,ger=.1),
 k("yine","q03b",[z("Kapı yeniden itildi.",ara=.5),z("Bu kez gelen,|Hz. Ömer'di (r.a.).")],1.12,1.28,ger=.45,efekt=[[.1,"kapi",-8]]),
 k("eski","c08",[z("Bir zamanlar|böyle bir kapıya|kılıcıyla gelmişti.")],1.0,1.14,ger=.6,son=.7,e=[al(.1)]),
 k("mujde2","q02",[z("Allah Resûlü (s.a.v.)|yine aynı sözü söyledi:",ara=.35),z("“İzin ver|ve onu cennetle müjdele.”",stil=NEBI)],1.24,1.36,ger=.05,son=.8),
 k("hamd","q07",[z("Hz. Ömer (r.a.)|Allah'a hamdetti.",ara=.45),z("Girdi, O'nun soluna oturdu.")],1.0,1.12,ger=.05),
 k("osman","q05b",[z("Üçüncü gelen,|Hz. Osman'dı (r.a.).",ara=.4),z("O da müjdelendi,|başına gelecek bir belayla|birlikte.")],1.0,1.12,ger=.3),
 k("yer","q02",[z("Kuyunun o yanında|yer kalmamıştı.",ara=.4),z("Hz. Osman (r.a.)|karşılarına oturdu.")],1.3,1.18,ger=.1),
 k("yordu","q06",[z("Büyük âlim|Saîd bin Müseyyeb,|bu oturuşu|kabirlerine yordu:",ara=.45),z("İkisi O'nun yanında,|Hz. Osman (r.a.) ayrı.")],1.0,1.14,ger=.15,son=.8),
 k("oturdu","q06",[z("Hz. Ömer (r.a.) o gün|O'nun yanına oturmuştu.",stil=SAKIN)],1.14,1.24,ger=.1),
 v("son","q06k",[z("Bir gün, yine O'nun yanı için|izin isteyecekti.",stil=SAKIN)],5,ger=.1,son=2.2,kaynak="Kaynak: Buhârî 3674, 3693, 3695")])
B[7]=("Ayakları Taşımadı",[
 v("olmedi","s01k",[z("“Allah Resûlü (s.a.v.)|ölmedi!”",ara=.4,stil=SOZ)],4,ger=.8,son=.8),
 k("soyleyen","s01b",[z("Medine'de bunu söyleyen,|Hz. Ömer'di (r.a.).")],1.2,1.35,.5,.42,ger=.7),
 bas(7,"s02b","Ayakları Taşımadı"),
 k("haber","s03",[z("Vefat haberi gelmişti.",ara=.4),z("Hz. Ömer (r.a.)|inanmıyordu:",ara=.3),z("“Allah O'nu elbette|geri gönderecek!”",stil=SOZ)],ger=.6),
 v("at","s04k",[z("Hz. Ebû Bekir (r.a.)|atıyla yetişti.")],ger=.7),
 k("oda","s05b",[z("Kimseyle konuşmadan|kızı Hz. Âişe'nin (r.anhâ)|odasına girdi.")],1.0,1.2,.5,.55,ger=.3,e=[al(.06)]),
 k("ortulu","s05b",[z("Allah Resûlü'nün (s.a.v.)|üzeri örtülüydü.",ara=.5,stil=NEBI),z("Eğildi, O'nu öptü,|ağladı.",stil=NEBI)],1.35,1.5,.5,.58,ger=.05,son=.8,e=[al(.06)]),
 k("anam","s06",[z("“Anam babam|sana feda olsun” dedi.",ara=.5,stil=NEBI),z("“Hayatında da güzeldin,|vefatında da güzelsin.”",stil=NEBI)],1.0,1.14,ger=.05,son=.9,e=[al(.06)]),
 k("cikti","s07b",[z("Sonra dışarı çıktı.",ara=.4),z("Hz. Ömer (r.a.)|hâlâ konuşuyordu.")],1.0,1.1,ger=.4),
 k("otur","s07b",[z("Hz. Ebû Bekir (r.a.),|“Otur, ey Ömer” dedi.",stil=SOZ)],1.35,1.45,.4,.5,ger=.4),
 k("dondu","s08",[z("Hz. Ömer (r.a.) oturmadı.",ara=.5),z("İnsanlar Hz. Ebû Bekir'e (r.a.)|döndü.")],1.0,1.08,ger=.35),
 k("hutbe","s08",[z("O da onlara şöyle dedi:",ara=.35),z("“Kim Muhammed'e (s.a.v.)|kulluk ediyorsa bilsin:|O öldü.",ara=.7,stil=SOZ),z("Kim Allah'a kulluk ediyorsa bilsin:|Allah diridir, ölmez.”",stil=SOZ)],1.15,1.35,.5,.45,ger=.2,son=.8),
 k("okudu","s09",[z("Ve bir âyet okudu.")],1.0,1.04,ger=.05),
 til("s09",3,144,"Muhammed ancak bir peygamberdir. Ondan önce de peygamberler gelip geçti. O ölür ya da öldürülürse, gerisin geriye mi döneceksiniz? Kim geri dönerse Allah'a hiçbir zarar veremez. Allah, şükredenleri mükâfatlandıracaktır. (Âl-i İmrân, 144)",560),
 k("sanki","s03",[z("Sanki bu âyeti|ilk kez duyuyorlardı.")],1.25,1.35,ger=.1),
 k("anladi","s02b",[z("Hz. Ömer (r.a.)|o an anladı.")],1.1,1.2,ger=.2,son=.8),
 k("cokdu","s10b",[z("Ayakları onu taşımadı.",ara=.7),z("Yere çöktü.",stil=SAKIN)],1.0,1.18,.5,.6,ger=.2,son=1.0,efekt=[[.1,"vurus",-8]]),
 k("son","s11",[],1.0,1.12,ger=.1,son=2.2,kaynak="Kaynak: Buhârî 1241, 3667, 4454")])
B[8]=("Emanet",[
 k("ne","a01b",[z("“Rabbine|ne diyeceksin?”",ara=.5,stil=SOZ),z("Hz. Ebû Bekir'e (r.a.)|ölüm döşeğinde|bunu sordular.")],1.0,1.14,ger=.5,son=.7,e=[al(.08)]),
 bas(8,"a02","Emanet"),
 k("hasta","a02",[z("Hz. Ebû Bekir (r.a.)|halifeydi ve ağır hastaydı.",ara=.45),z("Kendisinden sonra Müslümanların|birbirine düşmesinden|korkuyordu.")],1.0,1.16,.5,.55,ger=.35,e=[al(.08)]),
 k("isim","a05",[z("Yerine birini|bırakmak istiyordu.",ara=.4),z("Aklındaki isim,|Hz. Ömer'di (r.a.).")],1.0,1.12,ger=.35),
 k("avf","x08b",[z("Önce danıştı.",ara=.4),z("Abdurrahman bin Avf (r.a.),|“O, senin düşündüğünden de|üstündür” dedi.",stil=SOZ)],1.15,1.28,ger=.25),
 k("osman","a07",[z("Hz. Osman (r.a.),|“İçi, dışından daha iyidir.|Aramızda onun gibisi yok”|dedi.",stil=SOZ)],1.12,1.24,ger=.2),
 k("endise","a01b",[z("Ama bazıları|endişeliydi:",ara=.35),z("“Onun sertliğini görüyorsun.",ara=.35,stil=SOZ),z("Onu başımıza bıraktığın için|Rabbine ne diyeceksin?”",stil=SOZ)],1.15,1.32,.5,.5,ger=.6,son=.7,e=[al(.08)]),
 k("oturtun","a02",[z("Hz. Ebû Bekir (r.a.),|“Beni oturtun” dedi.",ara=.5,stil=SOZ),z("“Beni Allah'la mı|korkutuyorsunuz?",ara=.55,stil=SOZ),z("‘Allah'ım, başlarına|kullarının en hayırlısını|bıraktım’ derim.”",stil=SOZ)],1.16,1.4,.5,.55,ger=.4,son=.8,e=[al(.08)]),
 k("yazdirdi","a03b",[z("Vasiyetini|Hz. Osman'a (r.a.) yazdırdı.",ara=.4),z("Mektup mühürlendi.")],1.0,1.14,ger=.2,e=[al(.1)]),
 k("halk","a04",[z("Hz. Osman (r.a.)|halka sordu:",ara=.3),z("“Bu mektupta adı yazana|biat eder misiniz?”",ara=.55,stil=SOZ),z("“Evet” dediler.")],1.0,1.18,.5,.45,ger=.3),
 k("razi","a04",[z("Hepsi Hz. Ömer'e (r.a.)|razı oldu.")],1.22,1.32,.5,.45,ger=.15),
 k("vefat","r12",[z("Hz. Ebû Bekir (r.a.)|vefat etti.")],1.0,1.08,ger=.05,bas=.6,son=.8),
 v("minber","a05k",[z("Hz. Ömer (r.a.)|artık halifeydi.")],4,ger=.3),
 k("ilk","a05",[z("Minbere çıktığında|ilk sözü bir dua oldu:")],1.2,1.32,.5,.5,ger=.25),
 k("dua","a06b",[z("“Allah'ım, ben sertim,|beni yumuşat.",ara=.55,stil=SOZ),z("Zayıfım,|bana güç ver.",ara=.55,stil=SOZ),z("Cimriyim,|beni cömert eyle.”",stil=SOZ)],1.0,1.18,ger=.05,son=.9),
 k("son","a06b",[z("İnsanların endişe ettiği şeyi,|o Allah'a|kendisi söylemişti.",stil=SAKIN)],1.2,1.34,ger=.05,son=2.4,kaynak="Kaynak: İbn Sa'd, Tabakât")])
B[9]=("Muhafız",[
 k("kayip","t01",[z("Mağrur bir esir,|halifeyi arayanlara bakıp|“Kralınız kaybolmuş” dedi.")],1.0,1.12,ger=.5,son=.8),
 bas(9,"t02","Muhafız"),
 v("esir","t03k",[z("Hürmüzan, İran'ın|kumandanlarındandı.")],ger=.5),
 k("esir2","t03b",[z("Savaşta esir düşmüştü.",ara=.35),z("Halifenin karşısına çıkarılmak için|Medine'ye getirildi.")],1.15,1.3,.5,.42),
 k("ev","t04",[z("Ama halife|evinde yoktu.")],1.0,1.12,ger=.4),
 k("mescid","t05",[z("Mescide baktılar.",ara=.5),z("Hz. Ömer (r.a.)|üst giysisini yastık yapmış,|uyuyordu.")],1.0,1.3,.95,.62,ger=.15),
 k("bumu","t06b",[z("Hürmüzan şaşırdı:|“Kralınız bu mu?",ara=.5),z("Kapıcısı, muhafızı|yok mu?”")],1.0,1.14,ger=.35),
 k("korur","t07",[z("“Onu Allah korur”|dediler.",stil=SOZ)],1.0,1.1,ger=.1,son=.8),
 k("huzurlu","t06b",[z("Hürmüzan,|“İşte huzurlu kral budur”|dedi.")],1.4,1.55,.5,.5,ger=.1,son=.7),
 k("enes","t08b",[z("Herkes onun huzurunu|görüyordu.",ara=.5),z("Bir gün genç Enes (r.a.)|başka bir şey duydu.")],1.0,1.18,.5,.6,ger=.5),
 v("bahce","t09k",[z("Hz. Ömer (r.a.)|bir bahçeye girmişti.")],ger=.4,vson=2.5),
 k("yalniz","t09",[z("Yalnızdı.",ara=.4),z("Duvarın arkasında|Enes'in (r.a.) olduğunu|bilmiyordu.",ara=.4),z("Kendi kendine|konuşuyordu:")],1.1,1.25,.5,.5,ger=.5),
 k("soz","t10b",[z("“Hattâb'ın oğlu Ömer,|müminlerin emiri,|öyle mi?",ara=.6,stil=SOZ),z("Vallahi, ya Allah'tan korkarsın|ya da O sana azap eder.”",stil=SOZ)],1.0,1.2,ger=.65,son=.9),
 k("aramisti","t07",[z("Hürmüzan kapıda|bir muhafız aramıştı.")],1.1,1.2,ger=.2,son=.7),
 k("son","t09",[z("Muhafız,|içerideydi.",stil=SAKIN)],1.4,1.65,.5,.5,ger=.1,bas=.5,son=2.4,kaynak="Kaynak: İbn Sa'd, Tabakât")])
B[10]=("Kırbaç",[
 k("geldi","f1b",[z("Mısır'dan bir adam|Medine'ye geldi.",ara=.4),z("“Ey müminlerin emiri,|zulümden sana sığınıyorum!”",stil=SOZ)],1.0,1.14,ger=.5,son=.7),
 bas(10,"u05","Kırbaç"),
 v("yaris","f2k",[z("Rivayete göre bu adam,|Mısır'da bir yarış|kazanmıştı.")],4,ger=.4),
 k("kimi","f2",[z("Geçtiği kişi,|valinin oğluydu.")],1.1,1.24,.5,.5,ger=.5),
 k("vurdu","f3",[z("Valinin oğlu|onu kırbaçlamaya başladı.",ara=.45),z("Vururken|şöyle diyordu:",ara=.3),z("“Ben asillerin oğluyum!”",stil=SOZ)],1.0,1.2,ger=.85,son=.7,efekt=[[.05,"vurus",-6]]),
 k("suc","u05",[z("Adamın tek suçu,|yarışı kazanmaktı.")],1.05,1.22,.5,.55,ger=.6,son=.7),
 k("mektup","m15",[z("Mısır valisi,|Amr bin Âs'tı (r.a.).",ara=.4),z("Hz. Ömer (r.a.)|ona mektup yazdı:",ara=.3),z("“Gel.|Oğlunu da getir.”",stil=SOZ)],1.0,1.14,ger=.5),
 k("geldiler","f5",[z("Baba oğul|Medine'ye geldiler.")],1.0,1.1,ger=.5),
 k("nerede","f4",[z("Hz. Ömer (r.a.) sordu:|“Mısırlı nerede?”",ara=.45,stil=SOZ),z("Kırbacı ona verdi:|“Al, sen vur.”",stil=SOZ)],1.0,1.2,.5,.5,ger=.7,son=.7),
 k("hak","u06",[z("Adam, valinin oğluna vurdu.",ara=.5),z("Hakkını aldı.")],1.0,1.12,ger=.6),
 k("simdi","f5",[z("Sonra Hz. Ömer (r.a.)|valiyi gösterdi:|“Şimdi de ona vur.”",stil=SOZ)],1.15,1.3,.4,.45,ger=.75,son=.7),
 k("oglu","f1b",[z("Adam durdu:",ara=.35),z("“Ey müminlerin emiri,|bana vuran oğluydu.|Ben hakkımı aldım.”",stil=SOZ)],1.2,1.32,.5,.5,ger=.3,son=.7),
 k("kole","f6",[z("Hz. Ömer (r.a.)|valiye döndü:",ara=.35),z("“Annelerinin hür doğurduğu|insanları",ara=.12,stil=SOZ),z("ne zamandan beri|köle ediniyorsunuz?”",stil=SOZ)],1.0,1.2,.5,.45,ger=.4,son=1.0),
 k("bilmiyordum","f5",[z("Amr (r.a.),|“Haberim yoktu.|Bu adam bana gelmedi” dedi.")],1.25,1.32,.35,.45,ger=.25),
 v("son","u10k",[z("O gün kırbaç,|vuranın elinden çıkıp|vurulanın eline geçti.",stil=SAKIN)],5,ger=.1,son=2.2,kaynak="Kaynak: İbn Abdilhakem, Fütûhu Mısr")])
B[11]=("Sırtındaki Çuval",[
 v("cuval","w01k",[z("Halifenin sırtında|iki çuval vardı.")],4,ger=.4),
 bas(11,"w02","Sırtındaki Çuval"),
 k("kurak","w02",[z("Aylardır|yağmur yağmıyordu.",ara=.4),z("Toprak kül rengine|dönmüştü.")],1.05,1.18,ger=.5),
 k("aclar","w03",[z("Binlerce aç insan|Medine'ye sığınmıştı.")],1.0,1.14,ger=.5),
 v("nobet","w04k",[z("Ebû Hüreyre (r.a.)|yolda onu gördü.")],ger=.35),
 k("nobet2","w04",[z("Yükü nöbetleşe|taşıdılar.",ara=.4),z("Şehrin dışında|yirmi kadar çadıra vardılar.")],1.15,1.28,.5,.45,ger=.35),
 k("cadir","w06b",[z("Hz. Ömer (r.a.) sordu:|“Sizi buraya ne getirdi?”",stil=SOZ)],1.0,1.14,ger=.4),
 k("kitlik","w05",[z("“Kıtlık getirdi”|dediler.")],1.1,1.2,ger=.4,son=.9),
 k("deri","w07",[z("Bir deri çıkarıp|gösterdiler.",ara=.4),z("Ölmüş hayvanın derisiydi.",ara=.4),z("Onu kızartıp|yiyorlardı.")],1.0,1.18,ger=.6,son=.8,e=[al(.12)]),
 v("pisirir","w08k",[z("Hz. Ömer (r.a.)|üst giysisini attı.")],ger=.2),
 k("doyana","w08b",[z("Onlar doyana kadar|yemek pişirdi.")],1.15,1.28,.5,.6,ger=.15,e=[al(.14)]),
 k("kase","w09",[],1.0,1.1,ger=.05,son=1.6,e=[al(.1)]),
 k("et","w10",[z("Başkalarına yemek pişiren halife,|kendisi et yemiyordu.",ara=.45),z("Yemin etmişti:|Halk bolluğa kavuşana kadar|et de tereyağı da yoktu.")],1.0,1.2,.5,.6,ger=.2,e=[al(.08)]),
 k("karin","w11",[z("Bir gün karnı guruldadı.",ara=.4),z("Parmağıyla|karnına vurdu:")],1.0,1.12,ger=.2),
 k("gurulda","w11",[z("“İstediğin kadar gurulda.",ara=.5,stil=SOZ),z("Halk rahatlayana kadar|sana zeytinyağından|başkası yok.”",stil=SAKIN)],1.25,1.45,.5,.52,ger=.1,son=2.4,kaynak="Kaynak: İbn Sa'd, Tabakât")])
B[12]=("Kaderden Kadere",[
 k("kacis","x01",[z("“Allah'ın kaderinden mi|kaçıyorsun?”",stil=SOZ)],1.0,1.12,ger=.6,son=.8),
 bas(12,"x02","Kaderden Kadere"),
 k("kim","x06",[z("Soruyu soran,|Şam ordusunun komutanıydı.",ara=.4),z("Sorduğu kişi,|halife Hz. Ömer'di (r.a.).")],1.0,1.12),
 v("yol","x03k",[z("Hz. Ömer (r.a.)|Şam'a gidiyordu.")],ger=.35),
 k("haber","x04b",[z("Yolda haber geldi:")],1.0,1.14,ger=.7),
 k("veba","x02",[z("Şam'da veba vardı.")],1.15,1.35,.5,.4,ger=.8,efekt=[[.05,"vurus",-8]]),
 k("danis","x05b",[z("Yanındakilere danıştı|ve kararını verdi.",ara=.4),z("Sabah döneceklerdi.")],1.0,1.14,ger=.5,e=[al(.08)]),
 k("iste","x06",[z("Ebû Ubeyde (r.a.)|işte bu kararı|soruyordu.")],1.25,1.35,.64,.45,ger=.5),
 k("evet","x01",[z("Hz. Ömer (r.a.),|“Evet” dedi.",ara=.5,stil=SOZ),z("“Allah'ın kaderinden,|yine Allah'ın kaderine|kaçıyoruz.”",stil=SOZ)],1.2,1.35,.38,.45,ger=.25,son=.8),
 k("vadi","x07",[z("Sonra bir örnek verdi:",ara=.35),z("“Develerini bir vadiye indirsen,|bir yanı yeşil,|bir yanı kurak olsa…",ara=.5,stil=SOZ),z("Hangisinde otlatsan,|Allah'ın kaderi değil mi?”",stil=SOZ)],1.0,1.12,ger=.15,son=.8),
 k("avf","x08b",[z("O sırada|Abdurrahman bin Avf (r.a.)|geldi.",ara=.35),z("Bu konuşmada yoktu.")],1.0,1.14,ger=.35),
 k("bilgim","x08b",[z("“Bu konuda|bir bildiğim var” dedi.",ara=.35),z("“Allah Resûlü'nden (s.a.v.)|duydum.”")],1.35,1.45,.5,.5,ger=.3),
 k("hadis","x09",[z("Allah Resûlü (s.a.v.)|şöyle buyurmuştu:",ara=.35),z("“Bir yerde veba olduğunu duyarsanız|oraya girmeyin.",ara=.5,stil=NEBI),z("Bulunduğunuz yerde çıkarsa,|ondan kaçmak için|oradan ayrılmayın.”",stil=NEBI)],1.0,1.15,ger=.1,son=.8),
 k("hamd","x11b",[z("Hz. Ömer (r.a.)|Allah'a hamdetti.")],1.0,1.1,ger=.05,son=.7),
 v("son","x10k",[z("Ve Şam'ın kapısına varmadan|geri döndü.",stil=SAKIN)],5,ger=.1,son=2.0,kaynak="Kaynak: Buhârî 5729")])
B[13]=("Kırılacak Kapı",[
 k("sir","y08",[z("Huzeyfe (r.a.),|kimsenin bilmediği|bir sır taşıyordu.")],1.05,1.3,.35,.55,ger=.5,son=.7),
 bas(13,"y02","Kırılacak Kapı"),
 k("munafik","y04",[z("Allah Resûlü (s.a.v.),|münafıkların adlarını|yalnız ona söylemişti.",ara=.45),z("Münafık, inanmadığı hâlde|Müslüman görünen kişiydi.")],1.0,1.14,ger=.45,e=[al(.12)]),
 k("cenaze","g1c",[z("Hz. Ömer (r.a.)|şüphelendiği birinin cenazesinde|önce Huzeyfe'ye (r.a.) bakardı.",ara=.4),z("O namazı kılmıyorsa,|kendisi de kılmazdı.")],1.0,1.16,ger=.4),
 k("benmi","y04",[z("Bir gün ona sordu:|“Allah için söyle,|ben de onlardan mıyım?”",stil=SOZ)],1.16,1.32,.4,.5,ger=.65,son=.8,e=[al(.12)]),
 k("hayir","y04",[z("Huzeyfe (r.a.),|“Hayır” dedi.",ara=.5),z("“Ama senden sonra|bunu kimseye söylemem.”")],1.3,1.4,.65,.5,ger=.2,son=.7,e=[al(.12)]),
 k("fitne","y01b",[z("Huzeyfe (r.a.),|ileride çıkacak fitneleri de|biliyordu.",ara=.45),z("Hz. Ömer (r.a.) bir gün|onlardan birini sordu:")],1.0,1.14,ger=.5,e=[al(.12)]),
 v("deniz","y03k",[z("Müslümanları|deniz gibi dalgalandıracak olanı.")],4,ger=.85,son=.5),
 k("zarar","y02",[z("Huzeyfe (r.a.),|“Ondan sana zarar yok” dedi.",ara=.45),z("“Seninle onun arasında|kapalı bir kapı var.”")],1.0,1.14,ger=.4,son=.7),
 k("acilacak","y02",[z("Hz. Ömer (r.a.) sordu:|“O kapı açılacak mı,|kırılacak mı?”",stil=SOZ)],1.14,1.32,.5,.5,ger=.65,son=.7),
 k("kirilacak","y05",[z("Huzeyfe (r.a.) cevap verdi:",ara=.4),z("“Kırılacak.”",stil=SOZ)],1.2,1.35,.5,.5,ger=.9,bas=.5,son=1.0,efekt=[[.05,"vurus",0]]),
 k("kapanmaz","y06",[z("Hz. Ömer (r.a.),|“Öyleyse bir daha|hiç kapanmaz” dedi.",ara=.5,stil=SOZ),z("Açılan kapı kapanırdı.|Kırılan kapanmazdı.")],1.0,1.16,.5,.5,ger=.6,son=.8),
 k("sordular","y08",[z("Sonradan Huzeyfe'ye (r.a.)|sordular:|“O kapı kimdi?”")],1.1,1.25,.5,.5,ger=.5,son=.7),
 k("kapi","y09",[z("“Kapı, Ömer'dir.”",stil=SOZ)],1.0,1.1,ger=.3,bas=.8,son=1.1,efekt=[[.05,"vurus",-3]]),
 k("yani","y09",[z("O yaşadıkça|büyük fitne çıkmayacaktı.",ara=.5),z("Kapının kırılması,|onun öldürülmesiydi.")],1.12,1.28,.5,.5,ger=.5,son=.8),
 v("gece","y07k",[z("“Bunu biliyor muydu?”|dediler.",ara=.4),z("“Evet. Yarından önce|gecenin geleceğini|bildiği gibi.”",stil=SOZ)],5,ger=.4,son=.7),
 v("son","y09k",[z("Hz. Ömer (r.a.)|kendi ölümünü sormuştu.",ara=.5,stil=SAKIN),z("Ve cevabı anlamıştı.",stil=SAKIN)],6,ger=.1,son=2.2,kaynak="Kaynak: Buhârî 525, 3743; Müslim 144; İbn Kesîr")])
B[14]=("İzin",[
 k("namaz","z01",[z("Sabah namazında|tekbir getirdi.",ara=.7),z("Sonra sesi kesildi.")],1.0,1.12,ger=.5,son=.8,e=[al(.08)]),
 bas(14,"z02","İzin"),
 v("fitil","z02k",[],2,ger=.5,bas=.1,son=.1,vson=2.1),
 k("hancer","z01",[z("Hz. Ömer (r.a.) namazda|hançerlenmişti.")],1.3,1.45,.5,.5,ger=.6,son=.8,e=[]),
 k("yara","z03",[z("Yarası ağırdı.",ara=.5),z("Bir isteği kalmıştı:|iki arkadaşının yanına|defnedilmek.")],1.0,1.14,ger=.25,e=[al(.06)]),
 k("arkadas","s05b",[z("İki arkadaşı,|Allah Resûlü (s.a.v.)|ve Hz. Ebû Bekir'di (r.a.).",ara=.4),z("Hz. Âişe'nin (r.anhâ) odasında|yatıyorlardı.")],1.0,1.2,.5,.55,ger=.1,e=[al(.06)]),
 k("gonder","z03",[z("Oğlu Abdullah'ı (r.a.)|Hz. Âişe'ye (r.anhâ) gönderdi:",ara=.35),z("“‘Müminlerin emiri’ deme,|bugün emir değilim.",ara=.45,stil=SAKIN),z("‘Ömer izin istiyor’ de.”",stil=SAKIN)],1.25,1.4,.5,.5,ger=.15,e=[al(.06)]),
 v("abdullah","z04m",[],3,ger=.4,son=.3),
 k("agliyor","s05b",[z("Hz. Âişe (r.anhâ)|ağlıyordu.")],1.2,1.28,.5,.55,ger=.1,e=[al(.06)]),
 k("tercih","s05b",[z("“Orayı kendim için|istiyordum” dedi.",ara=.5,stil=NEBI),z("“Bugün onu|kendime tercih ediyorum.”",stil=NEBI)],1.35,1.55,.5,.57,ger=.05,son=.9,e=[al(.06)]),
 k("haber","z03",[z("Abdullah (r.a.)|izin haberini getirdi.",ara=.4),z("Hz. Ömer (r.a.)|Allah'a hamdetti:",ara=.3),z("“Benim için bundan önemli|bir şey yoktu.",stil=SAKIN)],1.1,1.2,.5,.5,ger=.1,e=[al(.06)]),
 k("yeniden","z07",[z("Ölünce beni oraya götür,|yeniden izin iste.",ara=.45,stil=SAKIN),z("Vermezse, Müslümanların|mezarlığına götür.”",stil=SAKIN)],1.0,1.12,ger=.1,son=.8),
 k("vefat","z06",[z("Vefat etti.",stil=SAKIN)],1.0,1.08,ger=.05,bas=.8,son=1.2,e=[toz(.3,(2,-5))]),
 k("kirildi","y06",[z("Huzeyfe'nin (r.a.)|haber verdiği kapı|kırılmıştı.")],1.0,1.14,ger=.6,son=.8,efekt=[[.05,"vurus",-4]]),
 v("tasidi","z08m",[z("Onu taşıdılar.",ara=.4),z("Abdullah (r.a.)|selam verdi.")],5,ger=.1),
 k("istiyor","s05b",[z("“Hattâb'ın oğlu Ömer|izin istiyor” dedi.",stil=NEBI)],1.05,1.15,.5,.55,ger=.1,son=1.0,e=[al(.06)]),
 k("iceri","z11",[z("Hz. Âişe (r.anhâ),|“Onu içeri alın” dedi.",stil=NEBI)],1.0,1.1,.5,.55,ger=.05,son=1.0,e=[al(.08)]),
 k("kapi1","c08",[z("Bir gün bir kapıya|kılıcıyla gelmişti.",ara=.4),z("Allah Resûlü (s.a.v.)|“Ona izin verin” buyurmuştu.",stil=NEBI)],1.0,1.14,ger=.1,e=[al(.1)]),
 k("kapi2","z10b",[z("Yıllar sonra|bir bahçe kapısına geldi.",ara=.4),z("Allah Resûlü (s.a.v.)|“Ona izin ver|ve onu cennetle müjdele” buyurdu.",stil=NEBI)],1.0,1.14,ger=.05),
 k("kapi3","z11",[z("Son kapıda|izni kendisi istedi.",stil=SAKIN)],1.15,1.3,.5,.55,ger=.05,son=.8,e=[al(.08)]),
 v("son","z11k",[z("Ve iki arkadaşının yanına|defnedildi.",stil=SAKIN)],6,ger=.05,son=2.8,kaynak="Kaynak: İbn Hişâm; Buhârî 3695, 3700")])
if __name__=="__main__":
    for n,(t,C) in B.items(): yaz(n,f"Kapı · {n}. Bölüm: {t}",C)
