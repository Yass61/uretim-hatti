# Furkan ses kılavuzu (Fable 5.2, 28.12.2026; Yasin B okumasını seçti: 28.12.2026 22:08)

## Uygulama notları (önce bunlar geçerli)
- **KANAL SESİ (Yasin, 01.01.2027 22:28: «Evet bu güzel»):** Enceladus, gemini-3.1-flash-tts-preview, BÜTÜN cümlelerde tek tarif: «Türkçe, sakin ve tok bir erkek hikâye anlatıcısı sesiyle, doğal hızda ve düz bir tonla oku. Gerilim katma, duygu ekleme. Cümle sonlarını yutma:». Paragraf tek nefeste okunur (ses_bol.py). «Yavaşla, sesi alçalt, ilk kez söyler gibi» türü cümle tarifleri ARTIK KULLANILMAZ; aşağıdaki tür başına tarifler geçersiz. Dede masalı ve sohbet hocası tarzları denendi, beğenilmedi.
- **KARAR (Yasin):** B okuması. «B daha dinlenebilir; A efekt yapmak için kasıyor gibi, videoda yorabilir.» Düz anlatım düz okunur; «gerilim kuran» talimatı kullanılmaz.
- Kabul: tür başına okuma talimatı; tek bendir vuruşu dizinin imzası (kart, son kare, yerine gelen söz); sürekli vurmalı fon yalnız 16. bölümde; cümle başına en çok bir efekt; kalabalık için tek tek ses değil yatak; ney yok.
- Tilavetten önce 1,8 sn, sonra 2,3 sn boşluk; altında ses yok.
- Uygulanmayan: «el izi» gibi Allah Resûlü'nü (s.a.v.) çağrıştıran görüntüye efekt; el izi çizilmiyor.
- Ölçüldü: Lyria tek vuruş üretemiyor (el çırpma verdi). Bendir kodla üretilir (`furkan_ses_dene.py: bendir`), 16. bölümde Lyria bitişi tutmazsa ritim de bu vuruştan dizilir.
- Dinleme denemesi: `anime/tarif/deneme/furkan_ses_dene.py` (A = Kapı düzeni, B = bu kılavuz).

Furkan ses kılavuzu
28 Ara 2026 · @Yasin
Furkan’ın sesi ekleyerek değil çekerek kurulur: tek ortam yatağı, cümle başına en çok bir efekt, önemli sözden önce sessizlik. Dizi boyunca 5 ses geri döner; müzik yalnız 16. bölümde 20 saniye vardır.
1. Ses kimliği
Furkan’ın sesi boş bir çölün sesidir: geniş, kuru, az. Anlatıcı önde ve yakındır; arkasında tek bir ortam yatağı durur, her cümlede en çok bir efekt duyulur. Gerilimi ses eklemek değil, sesi çekmek kurar. İzleyici birkaç bölümde şunu öğrenir: ortam çekildiğinde önemli bir söz gelir, tek bendir vurduğunda bir söz yerine gelmiştir. «Kapı»dan farkı ölçektir: orada bir oda vardı, burada ufuk var. Bu yüzden yatak daha geniş, sessizlikler daha uzun, vuruş daha derindir.
Ses	Anlamı	Ne zaman döner
Rüzgâr ve kum yatağı	Bedir’in kendisi, bekleyiş	Çöl ve Bedir sahnelerinin tamamında. Mekke ve Medine iç sahnelerinde yok
Tek bendir vuruşu	Verilen söz, yerine gelen söz	Bölüm kartında, her bölümün son karesinde ve erken kurulan bir sözün gerçekleştiği anda. Bölüm başına en çok 3
Kum dokunuşu	Küçük bir şeyin büyük sonucu	Bir nesne kuma değdiğinde: el izi, düşen örtü, hurmalar, bir avuç toprak, kabir toprağı. Yakın, kuru, tek başına
Bin kişinin uğultusu	Sayı ve tehdit	Kureyş ordusu görüntüdeyken. Pilotta bilerek yok, çünkü metin “ordu yoktu” diyor. 16. bölümde ilk kez uzaklaşır
Eşik sessizliği	Şimdi gelen söz sıradan söz değil	Tilavetten önce tam sessizlik. Allah Resûlü’nün (s.a.v.) sözünden önce ortam 0,7 sn çekilir, tam kesilmez
2. Bölüm kartının imza sesi
Tek dosya, 2,5 saniye, her bölümde aynen kullanılır.
Zaman (sn)	Ne olur
0,00–0,15	Ortam 150 ms’de kapanır
0,15–0,40	Tam sessizlik
0,40	Tek bendir vuruşu: avuç içiyle, derinin ortasına, “düm”. Doğal sönüm 1,2 sn
0,45–1,90	Avuçtan dökülen ince kum hışırtısı, vuruştan 12 dB aşağıda, 1,5 sn’de söner
2,10–2,50	Ortam 400 ms’de geri gelir
• Vuruşun gövdesi 180–300 Hz, atağı 2–4 kHz olmalı. Telefon hoparlörü 200 Hz altını vermez; derin ama boğuk bir davul telefonda yalnızca “tık” diye duyulur.
• Kuru kayıt. Yankı ya hiç ya da 0,6 sn’lik kısa oda.
• Tepe seviyesi −3 dBFS.
• Aynı vuruşun kumsuz hâli bölüm sonunda ve söz yerine geldiğinde kullanılır.
• Deneyip dinlenmeli: kum hışırtısı telefonda parazit gibi duyulursa çıkarılır, vuruş tek başına kalır.
3. Anlatıcı yönetimi
Gerilim yalnız soğuk açılışta ve merak cümlesinde kurulur; düz anlatım düzdür. Her cümlede “gerilim kuran” talimatı kullanılırsa bölümün tamamı aynı tonda kalır ve asıl gerilim anı fark edilmez.
Tür	TTS talimatı	Tempo	Önce (sn)	Sonra (sn)
Soğuk açılış	Sakin ve tok bir erkek hikâye anlatıcısı sesiyle oku. Alçak sesle ve yavaşça, önemli bir şeyi ilk kez söyler gibi oku. Cümlenin sonunda sesi yükseltme, düşür.	1,10	0,5	0,6
Düz anlatım	Sakin ve tok bir erkek hikâye anlatıcısı sesiyle, doğal hızda ve düz bir tonla oku. Gerilim katma, duygu ekleme. Virgüllerde kısa dur, cümle sonlarını yutma.	1,20	0,35	0,35
Düşman sözü	Aynı anlatıcı sesiyle oku, sesi değiştirme, taklit yapma. Tırnak içindeki sözü biraz daha sert ve kuru aktar. Bağırma, alay etme.	1,20	0,3	0,5
Sahabe sözü	Aynı anlatıcı sesiyle oku, sesi değiştirme, taklit yapma. Tırnak içindeki sözü sıcak ve kararlı aktar. Duyguyu abartma, ağlamaklı olma, bağırma.	1,15	0,3	0,6
Allah Resûlü’nün (s.a.v.) sözü	Aynı anlatıcı sesiyle oku, sesi değiştirme, taklit yapma. Tırnak içindeki sözü yavaşlayarak, alçak ve hürmetli bir sesle aktar. Vurgu yapma. Emir cümlesinde bile sesi yükseltme, yalnız netleştir.	1,05	0,7	0,9
Merak cümlesi	Sakin ve tok bir erkek hikâye anlatıcısı sesiyle oku. Sesi biraz alçalt ve yavaşla. Son cümleyi sesi yükseltmeden, yarım kalmış gibi bitir. Soru tonu kullanma.	1,10	1,2	1,0
• Her cümle ayrı üretilir; sessizlikler TTS’e bırakılmaz, ffmpeg ile eklenir. Tablodaki süreler cümlenin önüne ve arkasına konacak boşluktur.
• İki merak cümlesinin arası 0,8 sn. Son kelimeden 1,0 sn sonra kumsuz bendir vuruşu gelir.
• Tırnak içinde iki ayrı söz varsa (“Ehad. Ehad.”) arası 0,5 sn.
• Ayrı üretilen cümlelerin ses yüksekliği ve tınısı kayabilir. Her cümle aynı yüksekliğe getirilir (bölüm 7); tınısı belirgin kayan cümle yeniden üretilir.
• “(s.a.v.)” ve “(r.a.)” TTS’e açık yazılır, yoksa harf harf okunabilir.
• Deneyip dinlenmeli: tempo cümleden cümleye değiştiğinde geçiş duyuluyorsa tek tempo (1,15) kullanılır, yavaşlık yalnız talimat ve sessizlikle verilir.
• Deneyip dinlenmeli: Enceladus “alçak ve hürmetli” talimatında fısıltıya kayıyorsa talimattan “alçak” çıkarılır.
4. Sessizlik haritası
Tilavet, çevresindeki sessizlikle birlikte tek bir bloktur. Geçişte efekt, vuruş ya da süpürme sesi yoktur.
Adım	Süre (sn)	Ne olur
Anlatıcının son cümlesi biter	0	“…bir âyet indi:”
Ortam söner	1,0	Doğrusal sönüm, tam sessizliğe
Tam sessizlik	0,8	Hiçbir ses yok
Tilavet	kaydın süresi	Kayıt kendi doğal yankısıyla, altında hiçbir şey olmadan, bir kez
Tam sessizlik	1,5	Tilavetin son yankısı bittikten sonra sayılır
Ortam geri gelir	1,5	Yavaş giriş
Anlatıcı girer	ortam girişinin 0,8. saniyesinde	Düz anlatım tonuyla, gerilimsiz
• Tilavetten önce toplam 1,8 sn, sonra anlatıcıya kadar toplam 2,3 sn boşluk kalır. 55 saniyelik bölümde bu 4 saniye pazarlık konusu değildir; yer gerekiyorsa başka cümle arasından alınır.
• Tilavetten sonraki ilk cümlede efekt kullanılmaz.
• Tilavet hikâyenin sonunda ya da doğal bir durakta gelir. Hareketli bir sahnenin ortasında geliyorsa öncesindeki sönüm 1,5 sn’ye çıkar.
• Allah Resûlü’nün (s.a.v.) sözünden önce ortam 0,7 sn içinde 9 dB iner, söz bitince 0,9 sn içinde geri gelir. Tam sessizlik yalnız tilavete aittir; ikisi karışmamalı.
5. İki örnek bölümün ses planı
“Sessizlik” sütunu cümleden sonraki boşluğu gösterir.
Pilot: “Hangi Topluluk?”
Pilotun ses fikri yokluktur: ordu yok, uğultu yok, müzik yok. Bin kişinin uğultusu bu bölümde hiç duyulmaz.
Cümle	Ortam	Efekt	Anlatıcı	Sessizlik (sn)
Öğle sıcağında, göğsüne kocaman bir kaya koydular.	Öğle sıcağı tonu: rüzgârsız, kuru, ince bir cızırtı	Cümle bitince kayanın kuma oturuşu: tek, boğuk, kısa. İnleme yok	Soğuk açılış	0,6
Kart: FURKAN, 1. Bölüm	İmza sesi içinde kapanır ve açılır	İmza sesi (2,5 sn)	yok	0,4
Mekke’de, kızgın kumun üzerinde yatan Bilâl’di (r.a.).	Öğle sıcağı tonu	yok	Düz anlatım	0,4
Başında Ümeyye bin Halef duruyordu: “Ölünceye ya da dininden dönünceye kadar…”	Öğle sıcağı tonu	yok. Ümeyye durduğu için adım sesi konmaz	Düşman sözü	0,6
Bilâl’in tek cevabı vardı: “Ehad. Ehad.” Allah birdir.	“Ehad”dan önce 6 dB iner, “Allah birdir”den sonra geri gelir	yok. Bölümün en çıplak anı	Sahabe sözü; iki “Ehad” arası 0,5 sn	0,8
Müslümanlar azdı ve güçsüzdü.	Öğle sıcağı tonu	yok	Düz anlatım	0,4
O yıllarda Mekke’de bir âyet indi:	1,0 sn’de söner	yok	Düz anlatım, biraz yavaş	1,8 (sönüm dahil)
Tilavet: Kamer, 45	yok	yok	yok	1,5, sonra ortam 1,5 sn’de girer
Rivayete göre Hz. Ömer (r.a.) duydu, kendi kendine sordu: “Hangi topluluk?”	Rüzgâr ve kum yatağı, kısık. Dizide ilk kez duyulur	yok	Düz anlatım; soru sahabe sözü tonunda, alçak	0,9
Karşılarında bir ordu yoktu. Kendilerinin de ordusu yoktu.	Rüzgâr 3 dB daha iner	yok. Uğultu bilerek kullanılmaz	Düz anlatım	0,5
Yıllar geçti. Müslümanlar Medine’ye göç etti. Soru cevapsız kaldı.	“Yıllar geçti”de rüzgâr 1,5 sn kabarıp iner	yok. Zaman geçişini rüzgâr taşır	Düz anlatım	1,2
Bir gün Bedir yolu göründü. Bir evde baba ile oğul, o yol için kura çekecekti.	Rüzgâr ve kum yatağı, tam seviyede	Son kelimeden 1,0 sn sonra kumsuz bendir vuruşu	Merak cümlesi; iki cümle arası 0,8 sn	1,5 sn kuyruk
16. bölüm: “Bir Avuç Toprak”
Bu bölümün ses fikri tersine dönüştür: uğultu ilk kez uzaklaşır, vurmalı fon doruğunda kesilir, bozgun sessizlikte anlatılır.
Cümle	Ortam	Efekt	Anlatıcı	Sessizlik (sn)
Allah Resûlü (s.a.v.) yerden bir avuç çakıllı toprak aldı.	Savaş uğultusu cümleden önce 0,7 sn’de çekilir	Kum dokunuşu: avuçlanan çakıllı toprak, yakın ve kuru	Soğuk açılış	0,6
Kart	İmza sesi içinde	İmza sesi	yok	0,4
Bedir’de savaş sürüyordu.	Bin kişinin uğultusu ve rüzgâr, tam seviye	yok	Düz anlatım	0,4
Toprağı Kureyş’e doğru attı: “Yüzler kararsın!”	Sözden önce 9 dB iner	Savrulan toprak: 0,6 sn hışırtı, sözden önce	Allah Resûlü’nün (s.a.v.) sözü	0,6
Sonra ashabına seslendi: “Hücum!”	İnik kalır	yok. Söz bağırılmaz	Allah Resûlü’nün (s.a.v.) sözü	0,3
(söz yok, 6 sn)	Uğultu geri gelir	Vurmalı fon başlar (0. sn). Kalabalık koşu yatağı	yok	yok
Toz kalktı. Rivayete göre o toprağın değmediği göz kalmadı.	Uğultu	Vurmalı fon anlatıcının altında 8 dB iner (6–12. sn)	Düz anlatım	yok
(söz yok, 5,5 sn)	Uğultu	Vurmalı fon doruğa çıkar, 17,5. sn’de tek vuruşla kesilir	yok	1,0 (vuruşun kuyruğu)
Saflar bozuldu. Bin kişi arkasını döndü. Kaçıyorlardı.	Yalnız rüzgâr. Uğultu 6 sn’de uzaklaşarak söner	yok. Bozgun sessizlikte anlatılır	Düz anlatım, yavaş; cümle araları 0,6 sn	0,8
Mekke’de inen âyetin son sözü de gerçekleşmişti: “Arkalarını dönüp kaçacaklar.”	Rüzgâr	Tırnaktan 0,6 sn sonra kumsuz bendir vuruşu: söz yerine geldi	Düz anlatım; tırnak içi yavaş	1,2
O gün Bilâl (r.a.) Ümeyye’yi gördü: “Ümeyye kurtulursa ben kurtulmayayım!”	Pilotun öğle sıcağı tonu 2 sn geri gelir, rüzgârın üstüne	yok. Ton, kayayı hatırlatır	Sahabe sözü; kararlı, bağırmadan	0,6
En iyi deve Ümeyye’yi kurtaramadı.	Rüzgâr	yok	Düz anlatım	0,8
Savaş bitti. Kur’ân, kazananlara şöyle dedi:	1,0 sn’de söner	yok	Düz anlatım	1,8 (sönüm dahil)
Tilavet: Enfâl, 17	yok	yok	yok	1,5, sonra ortam 1,5 sn’de girer
On dört Müslüman şehit olmuştu. Biri, kurada adı çıkan oğuldu.	Rüzgâr, kısık	yok	Düz anlatım, yavaş	0,9
Mekke hâlâ haber bekliyordu.	Rüzgâr	Son kelimeden 1,0 sn sonra kumsuz bendir vuruşu	Merak cümlesi	1,5 sn kuyruk
Bu bölümde bendir vuruşu üç kez gelir (kart, yerine gelen söz, son kare); sınır budur. Vurmalı fonun kesildiği vuruş bunlardan sayılmaz ama aynı tınıda olmalı.
6. 16. bölümün vurmalı bölümü
96 vuruş/dakika, 4/4, 8 ölçü, tam 20 saniye. Bir ölçü 2,5 saniyedir; kesmeler ölçü başlarına oturur. “Hücum!” sözünden 0,3 sn sonra başlar.
Zaman (sn)	Ölçü	Çalan	Anlatıcı
0,0–5,0	1–2	Yalnız bendir. Ölçünün 1. ve 3. vuruşunda “düm”: 1,25 sn’de bir, kalp atışı gibi	yok
5,0–10,0	3–4	Bendir her vuruşta. Kudüm aralarda yumuşak “tek”	6,0’da girer: “Toz kalktı…”
10,0–15,0	5–6	Tam “düm-tek” kalıbı, kudüm sekizlik vuruşlarla	12,0’da biter
15,0–17,5	7	Doruk. Yeni çalgı girmez, yalnız seviye ve yoğunluk artar	yok
17,5	8’in ilk vuruşu	Bendir ve kudüm birlikte tek vuruş; her şey kesilir	yok
17,5–20,0	8	Vuruşun doğal kuyruğu. Yerine hiçbir şey gelmez	18,5’te: “Saflar bozuldu.”
• Seviye 0–15 sn arasında toplam 6 dB yükselir. Anlatıcı konuşurken fon 8 dB iner.
• Hızlanma yok; tempo sabit kalır, yalnız vuruş sıklığı artar. Zikir temposunun etkisi sabitliğinden gelir.
Lyria istemi:
Solo frame drum (bendir) and small kettle drums (kudum), Sufi dhikr rhythm, 96 BPM, 4/4 time. Starts very sparse with a single deep bendir stroke every two beats, then gradually adds strokes over eight bars until it becomes a steady driving dum-tek ostinato. Dry, close, natural acoustic recording. Percussion only: no melody, no strings, no brass, no flute, no vocals, no choir, no chanting, no humming, no hand claps, no cymbals, no synthesizer, no reverb wash. Ends with one hard unison stroke followed by silence.
• Deneyip dinlenmeli: Lyria kuruluşu ve kesin bitişi istenen saniyede vermeyebilir. O durumda aynı istemle üç ayrı parça üretilir (“sparse”, “medium density”, “full driving”; hepsi 96 BPM) ve ölçü başlarında ffmpeg ile birbirine bağlanır. Bitiş vuruşu imza sesindeki bendirdir.
• Her üretim sonuna kadar dinlenir: üretken müzik bazen istenmediği hâlde insan sesine benzeyen dokular ekler.
7. Miks
Telefon hoparlörü 200 Hz altını vermez ve tek kanal gibi çalar. Önemli olan her şey 200 Hz ile 5 kHz arasında ve ortada durmalı.
Öğe	Seviye	Not
Anlatıcı	Her cümle −16 LUFS, tepe −3 dBTP	80 Hz altı kesilir; 3:1 hafif sıkıştırma; tam ortada
Tilavet	−17 LUFS, tepe −3 dBTP	Uzun heceler aynı değerde daha yüksek algılanır. Deneyip dinlenmeli
Ortam yatağı	Söz varken anlatıcıdan 18 dB aşağıda, söz yokken 12 dB	150 Hz altı kesilir; 2–4 kHz 3 dB kısılır ki söz anlaşılsın
Bin kişinin uğultusu	Söz varken 15 dB aşağıda, söz yokken 10 dB	Dar stereo
Kum dokunuşu ve öbür efektler	Tepe −12 dBFS; yakın plan efekt −9 dBFS	Sözle aynı anda çalmaz, cümle arasına oturur
Bendir vuruşu	Kartta tepe −3 dBFS, öbür yerlerde −6 dBFS	
Vurmalı fon	−20 LUFS’tan −14 LUFS’a yükselir; söz altında 8 dB iner	
Bölümün tamamı	−14 LUFS, tepe −1 dBTP, dinamik aralık en çok 8 LU	Son adım
• ffmpeg: son adımda iki geçişli loudnorm=I=-14:TP=-1:LRA=8, ikinci geçişte ölçülen değerler ve linear=true ile. Tek geçişli kullanım sessizlikleri yükseltir ve tilavetin çevresindeki boşluğu bozar.
• Ortamın söz altında inmesi için sidechaincompress; tilavet bloğunda yan zincir kapalı, ortam zaten yok.
• Her bölüm yayından önce telefon hoparlöründen orta seste ve tek kanala indirilmiş hâliyle dinlenir.
• Deneyip dinlenmeli: Instagram ve TikTok kendi ses yükseklik hedefini yayımlamıyor. −14 LUFS YouTube’un hedefidir ve öbürleri için güvenli başlangıçtır.
8. Üretilecek sesler
On beş dosya. Bölüm sayıları hikâyenin akışına göre tahmindir; 25 bölümün metni üzerinden kesinleşir.
Ad	Süre	Tarif	Kullanıldığı bölüm
imza_kart	2,5 sn	Bendir “düm” ve avuçtan dökülen kum (bölüm 2)	25
bendir_tek	1,8 sn	Aynı vuruşun kumsuz hâli; yumuşak ve sert iki kayıt	25
ruzgar_kum	60 sn döngü	Açık çölde hafif rüzgâr, ince kum hışırtısı; ıslık yok	yaklaşık 20
ogle_sicagi	30 sn döngü	Rüzgârsız, kuru, ince cızırtılı hava	yaklaşık 5
gece_ordugah	45 sn döngü	Uzak ateş çıtırtısı, çok hafif rüzgâr, arada bir hayvan soluklanması	yaklaşık 3
yagmur_kum	40 sn döngü	Kuma düşen yağmur; gök gürültüsü yok	1
bin_kisi	40 sn döngü	Uzak kalabalık: metal tıkırtısı, hayvan, seçilmeyen uğultu; bağırış ve kelime yok	yaklaşık 8
bin_kisi_uzaklasan	8 sn	bin_kisi dosyasından ffmpeg ile: 6 sn sönüm ve tizlerin kapanması. Yeni kayıt gerekmez	1–2
kum_dokunus	5 kısa ses, 0,4–1,2 sn	Avuçlama, savurma, kuma düşen kumaş, kuma düşen küçük taneler, kuma oturan ağırlık	yaklaşık 10
kalabalik_kosu	12 sn	Kumda koşan çok sayıda ayak; tek tek adım seçilmez	2
nal_yaklasan	10 sn	Uzaktan yaklaşan atlılar, kum zemin	2
yay_ok	2,5 sn	Gerilen yaylar (1 sn), topluca bırakılan oklar (1,5 sn)	1–2
kilic	3 kısa ses	Kınından çıkış, tek çarpışma, kuma düşüş	2–3
kuyu_tonu	20 sn döngü	Boş kuyu ağzında hafif, kalın hava uğultusu	2
vurmali_16	20 sn	Bendir ve kudüm (bölüm 6)	1
9. Kurallarda yanlış ya da eksik bulduklarım
Kuralların çoğu doğru. Üçü değişmeli, üçü açık yazılmalı.
Değişmesi gerekenler
1.  “Vurmalı fon yalnız 16. bölümde.” Sürekli fon için doğru, ama kural tek bendir vuruşunu da yasaklıyor gibi okunuyor. On beş bölüm boyunca hiç vurmalı duymayan kulak için 16. bölümün fonu başka bir diziden gelmiş gibi durur. Tek vuruş her bölümde duyulursa 16. bölüm o vuruşun çoğalması olur. Kural şöyle yazılmalı: sürekli vurmalı fon yalnız 16. bölümde; tek vuruş her bölümde serbest.
2.  Tempo 1,2 ve “doğal hızda oku”. İkisi çelişiyor. Soğuk açılış, merak cümlesi ve Allah Resûlü’nün (s.a.v.) sözü 1,2’de koşturur. Hürmet seste yavaşlık ve öncesindeki boşlukla duyulur; tek tempoda bu üç tür düz anlatımdan ayrılmaz.
3.  “Gerilim kuran” talimatının her cümleye verilmesi. Her cümle gerilimliyse hiçbiri gerilimli değildir. Talimat yalnız soğuk açılışa ve merak cümlesine kalmalı.
Açık yazılması gerekenler
4.  “Görüntüyle uyuşmayan ses konmaz.” Doğru ama eksik; tersi daha önemli: görünen her şeye ses konmaz. Üç kişi yürürken tek adım sesi sorunu üç adım sesi koyarak değil, grup yürüyüşünde adım sesini hiç kullanmayarak çözülür. Anlatıcılı bir işte her harekete ses koymak kargaşa üretir. Eklenecek kural: cümle başına en çok bir efekt, sözün üstüne efekt yok, kalabalık için tek tek ses değil yatak.
5.  “Çığlık ve inleme yok.” Doğru. Ama “insan sesi yok” diye okunursa savaş sahneleri steril kalır. Kelimesi seçilmeyen uzak kalabalık uğultusunun serbest olduğu yazılmalı.
6.  Ney. Yasak listesinde telli ve bakır nefesli var, ney yok. Önerim yine kullanmamak: dizi müziksiz daha güçlü ve 16. bölüm ancak o zaman tek kalır. Karar hangi yönde olursa olsun kural listesine girmeli.
Doğru bulduklarım ve sonuçları
• Tilavetin altında ses olmaması doğru; eksik olan çevresiydi. Ortam sönmeden kesilirse telefonda “ses gitti” sanılır (bölüm 4).
• Tilavetin kesilmemesi doğru, ama bedeli var: tilavetli bölümün süresi “tilavet + 4 sn” düşülerek planlanmalı. 55 saniyelik bölüme uzun âyet sığmaz.
• Allah Resûlü’nün (s.a.v.) sözünün sakin aktarılması “Hücum!” için de geçerli. Söz zayıf kalmaz; güç sözün ardından gelen sesten gelir.
• Melekler için ses üretilmemesi doğru. O anların sesi, ortamın çekilmesidir.
## Karakter sesleri: Çağrı ve Ömer dizisinden ölçüler (02.01.2027)
Kaynak: `konular/ornek/dublaj-uslubu/` (Çağrı TR/EN 90 dk'şar, Ömer dizisi TR dublaj ve Arapça aslı; model tahmini, aletle ölçüm değil). Gerçek sanatçının sesi kopyalanmaz (Yasin'e 02.01'de söylendi); yalnız okuma üslubu alınır. Ek ücret ve insan okuması yok (Yasin, 02.01 01:06).
- Ebû Cehil: keskin, genizden, metalik; saniyede 2-3 sözcük; cümle sonu sert kesilir. Kalın ve ağır DEĞİL.
- Ümeyye: kalın, hırıltılı, gırtlaktan; saniyede 2,5 sözcük; ilk heceye vurgu.
- Ebû Süfyan: temiz, kontrollü, saniyede 2. Hind: temiz, iğneleyici, bağırmadan.
- İki replik arası 0,3-0,8 sn. İç mekânda hafif taş oda yankısı, dışarıda rüzgâr. Ekler eksiksiz söylenir.
- Yapma: «korkuyor, gizliyor» gibi yığma duygu tarifi, metinde üç nokta. Okumayı yavaşlatıp kasıyor.
- `video_coz.py kiyas` puanı KULLANILMAZ: gerçek dublaj da 3,7-4,3 aldı (ayar ölçüsü `kiyas-ayar`), yani ayırt etmiyor.

## KARAKTER SESİ KARARI (Yasin, 02.01.2027 01:22: «Gayet iyi olmuş, ses seninkilere göre çok daha iyi»)
- Karakter replikleri okuma aracıyla (Gemini TTS) DEĞİL, video aracıyla konuşturulur: vidIQ `minimax-h3`, 768p, `draft:false`, `startFrameUrl` = bizim çizim, `spokenLine` + `spokenLanguage: tr`, `voiceover: off_not_suited`. 5 sn 30 kredi. Beğenilen örnek: `video/omer-video/kcehil1.mp4` (anime-kare dalı).
- İstemde ses tarifi: «proud, sharp, quick, natural conversational Turkish, firm mature male voice»; müzik, yazı yok; taş oda yankısı.
- Anlatıcı değişmez: Enceladus, düz okuma.
- Sınanacak: aynı kişinin sesi kliplerde aynı kalıyor mu. İngilizce sürüm için konuşan klipler ayrıca üretilir (ağız hareketi dile bağlı).
- Sahâbîler ve Allah Resûlü (s.a.v.) bu yolla KONUŞTURULMAZ; sözlerini anlatıcı aktarır.

## Karakter sesini sabit tutma (02.01.2027, Yasin'in sorusu: «sesler hep aynı mı olacak»)
Video modeli her klipte sesi yeniden uydurur; aynı ses garanti değildir. Çözüm iki adım:
1. Oyunculuk ve dudak: minimax-h3, `spokenLine` (vurgu, hız, duygu buradan gelir).
2. Ses rengi: `vidiq_edit_media op=change_voice`, karakterin SABİT voiceId'siyle. Söz ve zamanlama korunur, dudak bozulmaz. 3 saniyeye 1 kredi (klip başına 2-3).
Ölçüm (ortanca perde, Hz): Ümeyye 88/165/101 → 84/93/90 · Ebû Cehil 124/105 → 107/103.
Ortam sesi bu adımda silinir: özgün klibin sessiz yerlerindeki ortam ve hafif oda yankısı karışımda geri eklenir (`anime/deneme/en_iyi_deve_sabit_ses.py`).
Ses kadrosu (Yasin onayladı, 02.01.2027 02:00: «Tamam şimdi ses ve karakterle oturdu»): Ümeyye bin Halef = J17lijyP1BHYcM7ld0Rg · Ebû Cehil = IuRRIAcbQK5AQk1XevPj · Ümeyye'nin eşi = tek cümle, henüz sabitlenmedi. Bir karaktere verilen ses başka karaktere verilmez; artık değişmez.
Sınır: Türkçe hazır ses az (2 erkek, 2 kadın). Öteki roller yabancı seslerle denenir; Türkçe söyleyiş klipten geldiği için olabilir, her biri kulakla onaylanır.
