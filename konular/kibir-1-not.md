# Kibir 1: «Güzel giyinmek kibir mi?» (senarist notu)

20.12.2026 · `bolumler/guzel-giyinmek-kibir-mi/bolum.json` · 24 cümle · tahmini 122 sn (`kurgu.cizelge`) · `bolum.py` hatasız, uyarısız · commit edilmedi.

## Kurgu
- Açılış: başlıktaki soru + «bu soruyu bir sahabe sordu».
- Sahne 1 (Müslim): zerre kadar kibir sözü → elbise/ayakkabı sorusu → doruk: «Allah güzeldir, güzeli sever. Kibir, hakkı reddetmek ve insanları küçümsemektir.»
- Sahne 2 (Ebû Dâvûd 4092, süreyi 106 sn'den 122 sn'ye çıkarmak için eklendi): «kimsenin beni ayakkabı bağıyla bile geçmesini istemem; bu kibir mi?» → «Hayır.» Başlıktaki soruyu harfiyen soran rivayet budur.
- Ayet kartı: A'râf 31 (tilavetli, 12 sn). Lokmân 18 yerine bu seçildi; çünkü konu «güzel giyinmek serbest mi», ayet doğrudan onu söylüyor.
- Sahne 3 (Buhârî 5784): elbisesini kibirle sürüyen uyarısı → Hz. Ebû Bekir'in sözü → «Sen bunu kibirle yapanlardan değilsin.»
- Kapanış: iki tespit cümlesi, sonra açılış sorusuna dönüş ve ilk cevap. Öğüt/soru kapanışı yok.

## Kütüphanede yeniden doğrulananlar (hadis/*.jsonl.gz, kuran/kuran.jsonl.gz)
- Müslim kayıt 265 (sıra no): üç cümle de Arapça metinde var. Râvi Abdullah b. Mes'ûd.
- Tirmizî 1999: aynı sahne, «elbisem ve ayakkabım» birinci ağızdan; derece alanı: Şâkir/Elbânî «Sahih».
- Ebû Dâvûd 4092: Ebû Hüreyre'den; Elbânî «Sahih Isnaad», Zübeyr Ali Zaî «Sahih».
- Buhârî 5784 ve 3665: uyarı, Ebû Bekir'in sözü, cevap. Râvi Abdullah b. Ömer.
- A'râf 31: Arapça metin ve Elmalılı meali («Her mescide gidişinizde güzel giysilerinizi giyin»).

## Doğrulanamayanlar ve bilinçli seçimler
1. **«Müslim, Îmân» bâb adı kütüphane verisinden doğrulanamadı** (kayıtta yalnız no/arapca/turkce var). Dayanak: aynı kitabın daha sonraki kaydı 314, `sabit-b-kays` bölümünde «Müslim, Îmân 187» diye kullanılmış; 265 ondan önce. Yaygın numara (Îmân 147 / Abdülbâkî 91) ekrana yazılmadı.
2. **Soranın sahabe oluşu:** metinlerde «رجل» (bir adam) geçer, ad yok. Saygı dili gereği «bir sahabe» dendi; kimliği bilinmiyor.
3. **«Az önce duymuştu»:** Müslim'de söz ile soru art arda; arada geçen süre belirtilmez. Tirmizî 1999'da «bunun üzerine bir adam dedi».
4. **Yer ve zaman yok.** Hiçbir rivayette mekân verilmiyor; metinde mescid denmedi. Mescid avlusu görselleri temsilîdir.
5. **Ebû Bekir'in «endişesi»** hadiste duygu olarak geçmez; yalnız sözü vardır. Metinde «kendi halini anlattı» ve tefekkür etiketiyle «o uyarıyı kendi üstüne almıştı» dendi; «korktu/endişelendi» yazılmadı. `paylasim_metni`nde «endişe etti» geçiyor; istenirse yumuşatılır.
6. **Ebû Dâvûd 4092 kısaltıldı:** «bana güzellik sevdirildi, gördüğün kadarı da verildi» kısmı «güzelliği çok seviyordu» diye özetlendi. Cevabın lafzı Müslim'den biraz farklı («kibir, hakkı reddeden ve insanları küçümseyenin işidir»); «aynı şekilde tarif etti» dendi. İki sorucunun aynı kişi olup olmadığı bilinmiyor; «başka bir sahabe» ifadesi ayrı rivayet olmasına dayanır.
7. **«Cennete giremez»** hadisin kendi lafzı olarak verildi. Araştırma notundaki şerh kaydı (Hattâbî: cezasını çekmeden / ilk girenlerle giremez) metne girmedi; yorumlarda sorulursa cevap oradan.
8. **«Etek»** = izâr (belden aşağı örtü); 3665'te «sevb» (elbise).
9. **Etek uzunluğu fıkhî bir konu;** metin genelleme yapmıyor, yalnız «Ebû Bekir'in sarkan eteği kibir değildi» diyor.
10. **A'râf 31'in iniş sebebi** (Kâbe'yi çıplak tavaf) anlatılmadı; ayet yalnız mealiyle anıldı. Ayetin devamı (yiyin, için, israf etmeyin) kartta görünür, anlatıda yok.
11. **Tilavet süresi ölçülmedi:** 12 sn örnekten alındı; A'râf 31 Tekâsür 8'den uzun, ses dosyasıyla denenmeli.
12. Dinleyici jürisi koşulmadı. `yayin_zamani` yazılmadı.
