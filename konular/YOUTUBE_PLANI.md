# YouTube planı (araştırma 31.12.2026; dil ve çizim kararı Yasin'de)

**DİL KARARI (31.12.2026 21:37, Yasin: «profesyonel olarak en doğrusu ne ise onu yapalım»; amaç çok izlenme ve gelir):** YouTube'un ana dili İNGİLİZCE; Türkçe anlatım aynı videoya ikinci ses. Aşağıdaki «önce Türkçe» önerisi geçersizdir. Instagram, Facebook, TikTok Türkçe kalır.
- **Üçüncü ses Arapça (Yasin 31.12 21:41):** «Türkçe isteyen Türkçe izler, İngilizce isteyen İngilizce, hatta Arapça da yaparız». Sıra: İngilizce (ana), Türkçe, Arapça. Kanalın telefon doğrulaması TAMAM (31.12 21:51): 15 dk üstü video ve özel kapak açık.
- Dayanak: 1.000 izlenme başına tipik gelir ABD ~9 $, Türkiye ~1,1 $ (revenuelab.fyi, Ekim 2026; tahminî pazar verisi). İngilizce dinî izleyicinin çoğu düşük gelirli ülkelerden de gelebilir; gerçek oran ilk filmden ölçülür.
- İkinci ses özelliği kanalda açılmazsa: Türkçe film ayrı video olarak yüklenir.
- Para kazanma eşiği 1 Şubat 2027'den sonra başvuranlara 1.000 abone + 8.000 saat (bugün 4.000).
- Yapılacak: Kapı'nın İngilizce metni ve sesi (ana dili İngilizce birinin kulağıyla denetim gibi ikinci göz), İngilizce başlık/kapak, Türkçe başlık yerelleştirmesi. `dagit.py`'nin İngilizce şartı kalır.
## Ölçülenler (vidIQ, 31.12.2026)
- Shorts uzun videoyu kendiliğinden taşımıyor: Sahabe Vakti (10.11'de açıldı) 82 video, 5,57 mn izlenme, 4.570 abone; Shorts'ları 20-525 bin, 6-12 dk'lık uzunları 218-1.472. Müminin Dünyası 14,7 mn izlenme; uzunları 237-1.479.
- Tek parça «hayatı» filmi tutuyor: Bir Kıssa Bir Işık (2,1 bin abone) Hz. Osman 25:54 293.686, Hz. Ömer 41:40 90.505, Hz. Hamza 20:35 68.209; aynı kanalın 2-5 dk'lık yatayları 22-364. Beğeni oranı çok düşük (%0,2), sebebi bilinmiyor.
- İngilizce anime: Ummaz Studio Selmân-ı Fârisî 31:35 600.226, Ebû Zer 31:27 210.943, Hz. Hamza 33:48 144.057 (hepsi bir haftadan yeni); 3-4 dk'lıkları 2-45 bin.
- IlmNest (29,4 bin abone): Shorts 1:35-2:08, en iyileri 288-909 bin; bir yılda 2 bin izlenmeden buraya geldi.
- Furkan konularının Shorts karşılığı (Sahabe Vakti): Ebû Cehil 526 bin, Umeyr'in kılıcı 263 bin, Damdam 193 bin, üçe üç 182 bin, Ebû Bekir-oğlu 156 bin, Bilâl 90 bin, Ebû Ubeyde 81 bin, Huzeyfe 37 bin, kura 32 bin. Adı bilinen kişi ve somut an öne çıkıyor.
## Kurallar
- Genel şablonla seri üretilmiş yapay zekâ videosu para kazanmaz; her videonun ayrı hikâyesi olmalı (support 1311392).
- 1 dakikadan uzun Shorts'ta herhangi bir Content ID talebi videoyu dünyada kapatır (support 15424877). TİLAVET İÇİN: her Shorts önce GİZLİ yüklenir, talep yoksa açılır.
- Shorts'tan uzuna bağlantı («İlgili video»), ikinci ses dili, bölümler ve tıklanır bağlantı gelişmiş özellik ister (kimlik/video doğrulaması ya da kanal geçmişi). 15 dk üstü video ve özel kapak telefon doğrulaması ister.
## Düzen
1. Merkez: her dizinin tek parça filmi, yatay, 20 dk+. Başlık «Hz. Ömer'in (r.a.) Hayatı | …».
2. Her bölüm Shorts; «İlgili video» = film; son 5 saniyede sözlü ve görsel yönlendirme.
3. Instagram/Facebook/TikTok bölümlerinin sonunda «Tamamı YouTube'da» kartı, açıklamada tek satır, profil bağlantısı, hikâye bağlantısı.
4. Kapı filmi 7 Şubat akşamı, Shorts'lar 8 Şubat'tan.
5. Yatay çevirme: 126 kare; geniş planlar yanlara genişletilir (0,05 $/kare, en çok ~6,3 $), yakın planlar kırpılır.
## Ses
Aynı ses (Enceladus) yeni model gemini-3.8-flash-tts; prova anime/ses-provasi-3138-ses.json (eski 23 sn, yeni 33 sn). Karar Yasin'de.
## Ölçü
Film: ilk 30 sn tutma, ortalama izleme, tıklama oranı. Shorts: izlemeyi seçen oranı, ilgili videoya tıklama. Yedi gün dolmadan karar yok; tek seferde tek değişiklik.

## Uzun film kapağı kuralı (Yasin, 01.01.2027)
- Yazı ve asıl nesne kapağın ÜST yarısında. Televizyonda video durunca alttaki önerilerde kapağın yalnız üstü görünüyor (Yasin'in aktardığı gözlem; resmî kaynakta bulunmadı, kurala engel değil).
- Sağ alt köşe boş: süre etiketi oraya gelir. Alt yarıda yalnız zemin/görüntü.
- En çok 3-4 sözcük, iri, yüksek karşıtlık. Kapak yayından önce üç boyda bakılır: telefon (küçük), televizyon (uzaktan), yalnız üst yarısı kırpılmış.
- Denemede 1. sıraya uzaktan en rahat okunan kapak konur: dinamik kapakta televizyon, arama ve kanal sayfası hep varsayılanı gösterir (online-tech-tips, YouTube Yardım'a dayanarak); A/B denemede kazanan çıkmazsa da ilk yüklenen kalır (support.google.com/youtube/answer/16391400).
- Her film için üç kapak hazırlanır. Deneme gelişmiş özellik ve bilgisayarda Studio ister.
