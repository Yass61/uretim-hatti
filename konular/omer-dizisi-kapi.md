# «Kapı» — Hz. Ömer (r.a.) mini dizisi (öneri 25.12.2026; metin onayı bekleniyor, üretim yok)

**Omurga.** Kılıçla bir kapıya giden adam, sonunda bir kapıda izin bekler. Açılış cümlesinin («yanına defnedilecekti») karşılığı son bölümde gelir. Her bölümde bir kapı vardır.

| # | Ad | Olay | Kaynak | Bölümü bitiren an |
|---|---|---|---|---|
| 1 | Kılıç | Ümmü Abdullah'ın (r.anhâ) göçü; yola çıkış; Nuaym (r.a.) | İbn Hişâm 342-344 | kız kardeşin kapısı, içeriden Tâhâ |
| 2 | Sayfa | kız kardeş, yara, yıkanma, sayfa | İbn Hişâm 344-345 | kılıcını yeniden kuşanır, Safâ'ya yürür |
| 3 | İçeridekiler | kapı aralığı, Hz. Hamza (r.a.), Peygamberimizin karşılaması | İbn Hişâm 345-346; Tirmizî 3681 | içerideki tekbir |
| 4 | Üç Soru, Üç Sükût | Hudeybiye itirazı; yolda cevapsız kalması; «hakkımda âyet iner» korkusu | Buhârî 2731, 4833 | inen Fetih sûresidir |
| 5 | Ayakları Taşımadı | vefat günü; Hz. Ebû Bekir'in (r.a.) okuduğu Âl-i İmrân 144 | Buhârî 1241, 3667, 4454 | yere çöker |
| 6 | Sırtındaki Çuval | kuraklık yılı; yağ ve et yememesi; Ebû Hüreyre (r.a.) anlatır | İbn Sa'd (kütüphane s. 905-907) | gece duası: «Ümmetin helâkini benim elimle kılma» |
| 7 | Kırılacak Kapı | «Yolunda şehadet, Resûlünün şehrinde ölüm»; Hz. Hafsa'nın (r.anhâ) «nasıl olur?»u; Huzeyfe (r.a.): kapı kırılacak | Buhârî 1890, 525; İbn Sa'd s. 920 | «Kapı Ömer'dir» |
| 8 | İzin | sabah namazı; Hz. Âişe'den (r.anhâ) izin; «ölünce bir daha sor» | Buhârî 3700 | kapıda son izin |

Dikkat: 1-3. bölümün omurgasını İbn İshak «bana ulaştığına göre» diye verir (senedsiz siyer rivayeti); ekranda «İbn Hişâm, es-Sîre» yazılır. 6. bölümün çoğu Vâkıdî yoluyla; «İbn Sa'd aktarıyor» denir. Tencere kaynatan kadın kıssası kütüphanede bulunamadı, alınmadı.
İbn Hişâm'da kılıç «kuşanılmış»tır, çekilmiş değildir: «öldürmek için çekildi» yerine «öldürmek için evden çıktı».

## Anlatım kuralları (araştırmadan)
1. Gerilim soruyla değil BİLGİ FARKIYLA: izleyici, sahnedekinin bilmediğini bilir (Nuaym gizli müslüman; içeridekiler kılıcı görür, niyeti bilmez). Anlatıcı «peki ne oldu?» demez.
2. Her bölüm bir şeyi geri dönülmez biçimde değiştirir ve bir şeyi çözer; bitiş yeni bir EYLEM, soru değil.
3. İki söz birbirine «sonra» ile değil «ama / bu yüzden» ile bağlanır.
4. Sabit eşya: kılıç/el, kapı, sayfa. Aynı el kılıcı sıkar, sayfayı tutar, çuval taşır, izin bekler.
5. Bilgi sahnenin içinde verilir; ders cümlesi yalnız son bölümde.
6. Saygı: ilk geçişte ve ekranda daima Hz. Ömer (r.a.); (s.a.v.) seslendirilir. Yüz gösterilmez. Peygamberimiz hiçbir biçimde çizilmez. Mushaf/sayfa yerde ya da kılıç yanında durmaz. Kız kardeşin yaralanması gösterilmez. Tilavetin altında başka ses olmaz.

## Hareket (video modeli yok): poz levhası
Tek görselde aynı kişinin 4 ardışık duruşu, yeşil zemin (`kare_uret.py` `levha`), `anime/poz.py` ile sahneye basılır; duruş saniyede 8, kamera 24. Kanıt: `anime/hareket_dene.py` (yürüyüş: 4 duruş + aynası = tam döngü; kılıç: iki hücre iç içe kayar; el: 4 duruş).
Sınırlar: konuşan yüz, dövüş, kalabalık yok; el sahnesinde duruşlar arası kayma kesmeyle örtülür. Video modeli (Wan 3.0, en çok 3 $) yalnız bununla olmayan çekim için, onay verildi.
Maliyet: 2K görsel 0,050 $, 4K 0,113 $.

## 1. Bölüm metni: Kılıç (taslak 1)
Bkz. sohbet 25.12.2026; onaydan sonra buraya işlenir.

**Yasin 25.12.2026 22:19:** 1. bölüm metni iyi. Poz levhasıyla YÜRÜYÜŞ reddedildi («seke seke, havada gidiyor»): levha yürüyüşte KULLANILMAZ; kılıç gibi kayan eşyada kullanılabilir. Eski Tâhâ dizisi durduruldu. Hedef: aynı hikâyeler YouTube'da tam bölüm; TikTok vb. de dahil.

## Hareket, güncel: Gemini Omni (`anime/video_uret.py`, "Anime kareleri video modeliyle")
`gemini-omni-1.2-flash`, 720p, 0,07 $/sn, çizimlerle aynı hesap (fal anahtarı bu depoda geçersiz, 401). Klip 5 sn'de ~20 sn'de gelir. İyi kareler: w2 (ayak), w4 (yürüyüş), w5 (karşılaşma).
Dersler: başlangıç karesindeki kusur (kütle gölge) klibe taşınır, önce kare düzeltilir. «Başını çevir» denirse yüz açılır: Hz. Ömer (r.a.) klibinde baş dönüşü istenmez, «yüz hiç görünmez, başını çevirmez» yazılır. Her klip kare kare denetlenmeden gönderilmez.

**25.12.2026 22:55 · 1. bölüm üretimi (Yasin onayladı, tavan 4 $):** Gemini ön ödemeli bakiyesi bitti (402); hiçbir yeni kare çizilmedi, harcama yok. Hazır olanlar: `anime/kapi-1-film.json` (23 söz, 26 çekim), `omer-kare.json` g01-g13, `omer-video.json` v01-v13, `klip/` (anime-kare dalı).
Bakiye gelince sıra: "Anime kareleri" (omer-kare, g01-g11 g13) → gözle denetle → "Anime kareleri video modeliyle" (v01 v03 v04 v05 v07 v08 v12 v13) → kare kare denetle → "Anime filmi" (kapi-1, gonder=false) → denetle → gonder=true.

**25.12.2026 23:45 · 1. bölüm bitti, Telegram'a gitti (yayın kararı Yasin'de).** 119 sn, 26 çekim, ≈3,2 $ (18 kare, 31 sn klip, ses). Tarif `anime/kapi-1-film.json`; tekrar üretim ücretsiz (sesler `ses/kapi-1` belleğinde), ~8 dk.
Dersler: ibareler (s.a.v./r.a.) süreyi ~8 sn uzatır, metin 75-80 sn tahmin edilirken 119 çıktı → sonraki metin ~140 sözcük. «Başı kadraj dışında» istemi BAŞSIZ kişi çizdirir: yerine ayak/etek, el, sırt ya da ışık. Yan kişiler başka renk giyer (lacivert pelerin + beyaz sarık yalnız Hz. Ömer (r.a.)). Diz çökmüş kişi + ayakta kişi kadrajı kullanılmaz. Altyazı `bol` alanıyla elle bölünür; ibare addan ayrılmaz.

**26.12.2026:** Yasin 1. bölümü «harika» buldu, açılış cümlesi aynen kalıyor. 2 ve 3. bölümün metnini onayladı; yayın 28-29-30.12 19:00. 1. bölüm takvimde. 2-3 Telegram'da onay düğmesiyle.
Tarifler `anime/tarif/kapi{1,2,3}.py` (ortak.py). `ayet_yer` âyet yazısını aşağı alır: **âyet yazısının gölgesi hiçbir kişinin başını örtmez.** Klipte kapıdan giren «siluet» istenmez (yüz seçiliyor, gölge kopuyor); kapı açılır, sonra ayak/sırt karesine kesilir. Metinde sahabe hanımı: saç, boyun, ağız hiç görünmez.

## Dizinin tamamı (öneri, Yasin istedi: «baştan sona, bu kalitede»)
12 bölüm, üç kısım; 9 bölüm yazılacak. Bölüm başına ~3-4 $.
- **I. Kapı:** 1 Kılıç · 2 Sayfa · 3 İçeridekiler (hazır)
- **II. Yanında:** 4 Gelmeyen (hicret sözleşmesi, Hişâm b. Âs; İbn Hişâm 474-476) · 5 Üç Soru, Üç Sükût (Hudeybiye; Buhârî 2731, 4833) · 6 Ayakları Taşımadı (vefat günü; Buhârî 1241, 3667, 4454)
- **III. Emanet:** 7 Kral mı, Halife mi? (İbn Sa'd 901) · 8 Yüz Kırbacın Hesabı (İbn Sa'd 891) · 9 Sırtındaki Çuval (Ramâde; İbn Sa'd 905-907) · 10 Kaderden Kadere (veba; Buhârî 5729) · 11 Kırılacak Kapı (Buhârî 525, 1890, 3675) · 12 İzin (Buhârî 3700)
YouTube: 1-6 ve 7-12 iki tam bölüm (~10'ar dk).

**Kural (26.12.2026):** metin Peygamberimizin (s.a.v.) bir fiilini (tutmak, vurmak, kalkmak) anlatırken karede hiçbir el, kol ya da başka kişi görünmez; izleyen O'nun sanır. Kapı karesinde kişi çerçeveden kısa çizilir.

**Kural (26.12.2026):** âyet yazılan sayfa YAZISIZ ve ışıklı çizilir; model «silik çizgi» deyince Latin harfi uyduruyor.

**Yasin 26.12.2026 16:49:** 12 bölüm kalıyor, 7 ve 8 çıkmıyor. Kapı metaforu finalde işlensin (12. bölüm yeniden yazıldı: üç kapı). Önce Kapı biter, sonraki diziler sonra. YouTube, TikTok vb. konsept hazır olmalı.

## Sadelik kuralı (Yasin, 26.12.2026 20:16: «4 biraz karışık; konsept akılda kalıcı, takibi kolay mini dizi»)
Her bölüm: tek olay · tek soru · yan kişi en çok 2 ad · bir cümlede özetlenebilir · yan hikâye yok. 4. bölüm buna göre yeniden yazıldı (Ayyâş (r.a.) hikâyesi çıktı). Aynı ölçüyle gözden geçirilecek: 7 (üç ayrı olay), 11 (dört ayrı sahne), 5 (iki olay).
Kapaklar 1-3'e eklendi, etiketler yenilendi (26.12.2026).

**Tek ses denemesi (Yasin, 26.12.2026 22:54: Hz. Ömer'in (r.a.) sesi rahatsız ediyor, hep anlatıcı olsa):** 4. bölüm bütünüyle anlatıcı sesiyle kuruldu. Beğenirse kural bütün diziye uygulanır; 1-3 takvimde ayrı sesli duruyor, kararı bekliyor.
**İki deneme (Yasin, 26.12.2026 23:00: «acele etmeyelim, 4'ü iki şekilde deneyelim, beğendiğimiz formatta tüm seriyi üretiriz»):** A = kapi-4 (hep anlatıcı), B = kapi-4-b (peygamberler ve baş kahraman anlatıcıdan, diğerleri kendi sesiyle; düğmesiz gönderilir). Karardan önce 1-3 yeniden üretilmez.
**26.12.2026 23:12:** Yasin 1-3'ü takvimden çektirdi (Postproxy'den silindi); 1. bölüm de ikinci biçimde denenir: kapi-1-b (düğmesiz).
**KARAR (Yasin, 27.12.2026 12:17): «ikinci biçim».** Peygamberler hiç seslendirilmez, dizinin baş kahramanının (burada Hz. Ömer r.a.) sözünü anlatıcı aktarır, diğer kişiler kendi sesiyle konuşur (kadın sesi dahil). Bütün dizilere uygulanır. Yeni öneri takvimi: 1-2-3 → 4, 5, 6 Ocak; 4 → 8 Ocak.
**27.12.2026 12:40 (Yasin): «Telegramdan uğraştırma beni, onaylamış say, üretime al.»** 1-4 onaylı sayıldı, takvime alındı; 5-12 metinleri onaylı, üretimi başladı (kareler toplu: r=5, s=6, t=7, u=8, w=9, x=10, y=11, z=12).
**27.12.2026:** 5-12 üretildi ve takvime girdi: 12, 15, 19, 22, 26, 29 Ocak, 2 ve 5 Şubat, 19:00. Telegram'a düğmesiz gönderildi. Ders: çalışan kare koşusu iptal edilince dal boşaldı, eski kareler baştan çizildi (~5 $ boşa); iki koruma eklendi. Peygamberimizin (s.a.v.) sözü okunurken karede tek kişi bırakılmaz.


## 27.12.2026 akşam (Yasin'in izleme notları)
- Tek ses: bütün sözleri anlatıcı aktarır (ikinci biçim kalktı).
- (r.a.)/(r.anhâ) bölümde isim başına bir kez okunur, sonra yalnız ekranda; (s.a.v.) hep okunur.
- 14 bölüm: 6 Müjde (cennetle müjde, Buhârî 3674) ve 8 Emanet (halife seçilişi) eklendi; 10 Kırbaç baştan (Mısırlı ve valinin oğlu, İbn Abdilhakem s.194-195, zincirin başı eksik: 'rivayete göre'); 13 Kırılacak Kapı açıldı.
- Takvimden çekildi; Yasin 'tamam' deyince konacak (4 Ocak - 12 Şubat).

- 27.12 20.32: Yasin 14 bölümü onayladı, hepsi takvimde (4 Ocak - 12 Şubat). YouTube için tek uzun video sordu; önerim: bölümler Shorts, sonda yatay tek film.
- 31.12: Yasin'in kararıyla 8-23 Şubat 2027'ye (Ramazan) taşındı.

## YouTube filmi (01.01.2027)
- Açılış önerisi (Yasin'e gösterildi, onay bekliyor; sorusuz, bilgi farkıyla): «Bu kılıç, Allah Resûlü'nü (s.a.v.) öldürmek için evden çıktı. Onu taşıyan adam, bugün O'nun yanında yatıyor. / Yıllar sonra, soğuk bir gecede, bir kadın ona halifeyi şikâyet etti. Halifenin, karşısında duran adam olduğunu bilmiyordu. O gece un çuvalını kendi sırtında taşıdı. / Bir gün ona bir kapının kırılacağını söylediler. O kapı kendisiydi. Bunu biliyordu. / Üç kapıdan geçti. Birine kılıçla geldi. Birinde cennetle müjdelendi. Sonuncusunda yalnız izin istedi. / Bu, Hz. Ömer'in (r.a.) hayatı.»
- 14 bölümün toplamı ~1.490 sn (~25 dk).
- **Tencere kaynatan kadın kıssası BULUNDU:** Taberî, Târîh 4/205-206 (Eslem'den, senedli: Ahmed b. Harb, Mus'ab ez-Zübeyrî, babası, Rebîa b. Osman, Zeyd b. Eslem, babası). OpenITI 0325AH/0310Tabari.Tarikh.Shamela0009783BK1. Yukarıdaki «bulunamadı» notu geçersiz. Yeni sahne olarak filme ve Shorts'a önerilecek. 11. bölüm bu kıssa DEĞİL (Ramâde yılı, Ebû Hüreyre).
