# TARZ: Zâviye anime dizilerinin tek kalıbı (28.12.2026)
Yasin: «Bir tarzımız olsa, konularda rastgele üretim ve düzeltmelerle uğraşmasak.» Kaynağı: onayladığı 14 Kapı bölümü ve bugüne kadarki düzeltmeleri. Yeni bir dizi bu kalıpla başlar; kalıp yalnız Yasin'in kararıyla değişir. Öteki dosyalarla çelişirse bu dosya geçerlidir.

## 1. Kuruluş (her bölümde aynı sıra)
1. **Soğuk açılış** (3-9 sn): hikâyenin en gergin tek anı, tek cümle.
2. **Bölüm kartı** (Kapı 2,8 sn; Furkan'dan itibaren 1,8 sn): DİZİ ADI / N. Bölüm · Ad, tek vuruş sesi.
3. **Yer ve kişiler:** kim, nerede, kime karşı. Tanıtılmayan ad geçmez.
4. **Tek olay**, sırasıyla. Her söz öncekine «ama» ya da «bu yüzden» ile bağlanabilir. İkinci olay = ikinci bölüm.
5. **Dönüm anı:** en sakin, en uzun çekim.
6. **Tilavet (varsa):** olay tamamlanınca. Önünde onu hazırlayan cümle («Kur'ân şöyle anlatır:»). Bir kez, kesilmez, altında ses yok, meal ekranda.
7. **Merak (Yasin 28.12.2026: «mini dizi gibi, izleyen diğer bölümü merak etmeli»):** olay tamamlanır, ardından en çok iki kısa cümle sonraki bölümün kapısını açar: biri öne çıkar, bir haber yola çıkar, biri bir şeyi arar. Olmamış şey uydurulmaz, soru sorulmaz, ders verilmez. Yalnız dizinin son bölümü bağlanarak biter (ya da sonraki diziyi açar).
   **Kesme noktası (Yasin 02.01.2027, Furkan 4'ü izleyince: «bir sonraki bölümü izlemesi için merakla bitmesi lazım, en iyi yabancı dizilerdeki gibi»):** son sahne haber vermez, olayın ORTASINDA kesilir: biri tehdit altındadır ya da karar vermek üzeredir, sonucu söylenmez, ekran aniden kararır. Denetim: son cümleden sonra izleyici «peki ne oldu?» diyebiliyor mu? Bölümün ana kişisinin akıbeti söylenmez (Furkan 4'te «Bedir'e kadar dönemedi» ipliği kapatıyordu). Bekleyen şey kaynakta gerçekten varsa kurulur.

**Dizi bütünü:** sonraki bölümün soğuk açılışı önceki bölümün merakına cevap verir. Her dizide en az iki uzun iplik vardır; başta atılır, birkaç bölüm sonra çözülür (Furkan: «Hangi topluluk?» 1 → 10 → 16; Ümeyye 1 → 4 → 16 → 17; kumda gösterilen yerler 7 → 20; sancaktar kardeşler 11 → 22). Yine de her bölüm tek başına anlaşılır: ilk üç cümlede yer ve kişi söylenir.

## 2. Ölçüler (`anime/tarz.py` çizimden önce denetler; uymayan çizilmez)
55-150 sn · 10-23 çekim, ortalama en az 4 sn · en çok 1,6 kelime/sn · cümle en çok 12 kelime · tilavet bölümün ilk yarısı geçmeden gelmez (%45) · çekim başına tek, yumuşak kamera hareketi (elde kamera titremesi yok; yavaşlatılan klipte ara kare hesaplanır).

## 3. Söz
Tek anlatıcı (Enceladus), sakin ve tok; tempo ve okuma talimatı cümlenin türüne göre (`ses-kilavuzu.md`, B okuması): düz 1,17 · sahabe sözü 1,12 · soğuk açılış ve merak 1,10 · Allah Resûlü'nün (s.a.v.) sözü 1,05. Dinleyeni yoran, efekt kovalayan okuma yok. Sade Türkçe. (r.a.) ilk geçişte okunur, sonra yalnız ekranda; (s.a.v.) hep okunur. «Mekke'nin büyükleri» değil «Mekkeli müşriklerin önde gelenleri». Rivayetin derecesi gerekiyorsa «rivayete göre». Klişe ve yapay soru yok.

## 4. Görüntü
Mürekkep çizgili, iki tonlu anime; derin lacivert gölge, tek sıcak ışık (kandil, kapı aralığı ya da alçak güneş). Tek kişi ya da tek eşya odakta; arkadan, elden, eşyadan. Her dizinin tekrar eden bir eşyası olur (Kapı: kapı ve kılıç; Furkan: kum ve iki saf). Yüz yok; peygamber ve melek çizilmez; kan ve yara yok; Allah Resûlü'nün (s.a.v.) sözü anlatılırken karede tek kişi yok.

## 5. Ses
Ortam sesi (rüzgâr, gece, kandil) ve birkaç gerçek ses. Sürekli müzik yok; imza tek bendir vuruşu (kart, son kare, yerine gelen söz). Cümle başına en çok bir efekt. Tilavetten önce 1,8 sn, sonra 2,3 sn boşluk.
**Savaş bölümü istisnası:** vurmalı fon ve hızlı kesme yalnız tek bir bölümde, en çok 20 sn, dövüşenler önceden tanıtılmışsa. Bölümün kalanı aynı sakin kalıpta.

## 6. İş sırası (düzeltme turunu bitirmek için)
1. Dizinin bütün metinleri bu kalıpta yazılır → Yasin bir kez okur, onaylar.
2. Dizinin ilk bölümü üretilir → Yasin izler. Düzeltmesi varsa **önce bu dosyaya** yazılır.
3. Kalan bölümler onaylı örnek üzerinden toplu üretilir; tek tek deneme yok.
4. **İkinci göz (30.12.2026):** `gozden-gecir.yml`; çizimden önce metin ve sahne planı (`konular/denetim/<bölüm>.md`), gönderilmeden önce bitmiş video. Uyarılar kaynakla ve kurallarla süzülür.
5. Gönderilmeden önce: `tarz.py`, bütün karelerin gözle kontrolü, ses ölçümü.
Yeni fikir üretimin ortasında uygulanmaz; bu dosyaya öneri olarak yazılır, sonraki diziye karar verilir.

## 7. Metin denetimi (28.12.2026, Gemini okumasından alınanlar)
- Kart sonrası ilk cümle «Bunu söyleyen… / Bunu soran…» kalıbıyla başlamaz; tilavet girişi her bölümde aynı cümle olmaz.
- Tilavet ortasından kesilmez (sonu «…» ile bırakılabilir).
- Sesli okunur: iki anlama gelen söz («Azdılar») değiştirilir, konuşanın kim olduğu cümlede söylenir.
- «Bu âyet bunun üzerine indi» yalnız kaynak açıkça öyle diyorsa yazılır.
- Metin bitince kaynağı görmemiş ikinci bir göze okutulur; uyarı kaynaktan bakılmadan uygulanmaz.
- **Pilot en güçlü görüntüyle açılır;** soyut soruyla değil, bir insanın başına gelen şeyle. Dizinin son bölümü pilottaki görüntüye döner ve dizinin adını açıklar.
- **Dizinin doruğu anında yaşanır;** geri dönüşle ya da ders çerçevesiyle anlatılmaz. Atılan her ipin bağlandığı bölüm yazılır.
- **Âyet her bölüme konmaz;** yalnız olayın parçasıysa okunur. Art arda bölümlerde aynı yerde ve aynı cümleyle gelmez.
- **Birbirine benzeyen adlar:** yan kişinin adı söylenmez («gözcü», «kurada adı çıkan oğul»), kaynak tablosunda yazılır.
- Hikâye uğruna duygu, bakış ya da hareket uydurulmaz; kaynakta yoksa cümle çıkar.
- **Her bölümün bir ana nesnesi vardır** (kaya, eşik, yular, örtü…); metnin altına tek satır görüntü notu yazılır. Önemli nesne sonraki bölümlerde geri döner (Fable 5.2 taslağından).
- Allah Resûlü'nün (s.a.v.) eli, el izi ya da gölgesi de çizilmez; O'nun dokunduğu nesne tek başına görünür. Sahabe için «adam» denmez.

## 8. Açılış ve merak (29.12.2026, Yasin'in getirdiği beş maddelik düzen; bizim verimizle karşılaştırıldı)
Veri: Instagram'ın «ilk 3 saniyede geçti» oranı 100+ izlenmeli gönderilerimizde %41,5-82. En çok izlenen kart (soz-019, 3.291 izlenme) aynı zamanda en düşük oranlısı. Eski hikâye videolarının erişimi ~10 kişi; onlardan sonuç çıkarılmaz.
- **Alındı:** ilk karede olay **ve** çelişki (iki kısa cümlede) · gerilim üç basamakta artar · düğümü mümkünse anlatıcı değil ana nesne çözer (kolye, örtü, boş yular).
- **Şartlı:** «yanlış bilineni düzelten cümle» yalnız kaynak açıkça düzeltiyorsa.
- **Dizide alınmadı:** son cümlenin başa dönmesi. Dizide son söz sonraki bölümü açar. Başa dönen kuruluş yalnız tek başına duran söz/âyet kartlarında denenir.
- Yayından sonra her bölümde bakılacak iki sayı: ilk 3 sn geçme oranı (hedef %45 altı) ve ortalama izleme / süre.

## 9. ÖNERİ: IlmNest'ten kurgu dersleri (29.12.2026, Yasin'in beğendiği «Sa'd b. Ebî Vakkâs, 2. Bölüm»; henüz uygulanmadı)
İncelenen: ekran kaydı, film ~102 sn, yaklaşık 3-4 sn'de bir çekim. Alınabilecekler:
- **Eşya zinciri:** ok yerden alınır → ele verilir → yaya konur → uçar. Her kesme aynı eşyayı izler; anlatı görüntüden okunur.
- **Perdeli geçiş:** kalkanlar kareyi karartır, karanlıktan yeni sahne açılır. Bizde: kapı kanadı, örtü, yular, kum.
- **Zaman atlaması:** kum fırtınası kareyi doldurur, «on yıl sonra» başka yerde açılır.
- **Ön plan derinliği:** kameranın önünden bulanık ayak ve gövdeler geçer.
- **Ölçek sıçraması:** yakın plan → tepeden bütün meydan.
Alınmayacaklar: Allah Resûlü'nü (s.a.v.) ışık silueti olarak göstermek, kan, yüze saplanan ok, parlayan gözler (onların imzası), kesintisiz hızlı tempo.
- **Örnek (29.12.2026 21:30):** `anime/tarif/sinema.py`, Bilâl (r.a.) sahnesi, 41 sn, 9 çekim, yaklaşık 3,35 $ (11 kare, 10 klip). Kare tarifinde işi değiştiren: uzun odak, merceğe çok yakın bulanık ön plan, katmanlı toz, ezilmiş gölge (`gk*` kareleri). Klip tarifinin son saniyesine perde (etek, kaya) yazılır. Yasin'in kararı: parlayan göz yok; insanlar bugüne kadarki gibi. Beğenirse Furkan bu kalıpla yapılır.
- **Furkan 1 tamamı (22:20):** `anime/tarif/sinema.py`, 89 sn, 17 sahne, yaklaşık 5,6 $ (21 kare, 16 klip). Beş durağan kare kodla canlandırıldı. Video modeli rüzgârı altın ışık şeridi olarak çizebiliyor (gg10, gg16): tarife "no light streaks" yaz.

- **Bitiş (Yasin 30.12.2026: «sondaki devamını anlatan sahne hızlı geçiyor»):** sonraki bölümü açan son sahne en az 8 sn, bitiş kartı en az 6 sn.
- **Ses denetimi (30.12.2026):** üretilen her ses yazıya dökülüp metinle karşılaştırılır (`gozden-gecir.yml`, `sesler`). Okuma talimatına «tırnak içindeki sözü» gibi okunabilecek ifade yazılmaz; ses bunu metne katıp okudu. «Sa'd» adı seslendirmeye «Saad» diye verilir, altyazıda «Sa'd» kalır.
- **«kura» (30.12.2026):** yavaş okutulunca «kur a» diye bölünüyor. Kısa tek kelimelik özneden sonra virgül konmaz, «kelimeyi bölmeden» denir; ses izine bakılır.
