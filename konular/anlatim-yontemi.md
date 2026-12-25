# Hikâye anlatım yöntemi (taslak öneri, 23.12.2026; Yasin onayı bekleniyor)

Niş önerisi: "Âyetin Hikâyesi" (nüzul sebebi, olayın içinden, konuşan kişilerle; doruk = tilavet).
Örnek hesap: @asrisaadetimiz (10,7 bin takipçi; son Reels 170-178 sn, 3,9-8,1 bin izlenme; 5-6 ses, 2-4 sn'de sahne, sonda cevapsız soru).

1. İlk cümle birinin ağzından. 2. İlk 10 sn'de tek soru, cevap âyete kadar yok. 3. Tek kahraman, tek dert.
4. Her cümle durumu değiştirir. 5. 2-4 ses; Peygamberimizin (s.a.v.) sözü yalnız anlatıcıdan, kendisi gösterilmez.
6. Diyalog uydurulmaz, kaynaktaki söz. 7. Ders tek cümle, en sonda. 8. Kaynak ekranda. 9. 60-75 sn.

Pilot: Havle (Mücâdele 1), eski hâli 10 kişiye ulaştı → sonra Abese, Tevbe 118. Ölçü: 3'ten 2'si 50 kişiyi geçerse biçim değişir.
Örnek hesap bakmak: vidIQ günlük ücretsiz 20 kredi (`vidiq_daily_credits_claim`): Reels listesi 5, video çözümleme 10, profil 5.

## Görsel şablon: Blender (23.12.2026 denemesi)
`blender/sablon.py` + `blender/film/<ad>.json` (kişiler, mekân, çekim listesi) → `Blender filmi` iş akışı → Telegram. Görüntü ücretsiz.
- Kişiler yüzsüz, eklemli; duyguyu eller, baş eğimi ve gövde taşır. Boş yüze yakın plan yapılmaz; yakın plan ellere.
- Her çekimin `neden` alanı dolu olur; en az üç farklı kadraj ve kamera hareketi. Kamera kesmeden önce durur.
- Kişiler 12 kare/sn, kamera ve ışık 24 kare/sn. Işık kaynağı sahnenin içinden gelir (kandil, ay). Işık hüzmesi kişinin üstüne konmaz.
- Yöntem okunan depolar: remi-kailli/blender-procedural-animation-skill, glitch00010/blender-procedural-scenes, DisturbedMediaGroup/claude-animation-skill, aminghaseminia/blender-animation-skill (MIT), lemomo-ai/lemo-opuscar (yalnız ilke; belge lisansı CC BY-NC).
- 25.12.2026: çekim `soz` alanı taşıyorsa `blender/seslendir.py` her kişiyi ayrı sesle okutur, süreyi sese göre kurar, okunanı yazıya döktürüp denetler. Kişiler arkadan ya da yarım arkadan çekilir; boş yüz görünmez. Renk karışımı RGB'de yapılır (YUV karışımı mora kaydırıyordu).
- **25.12.2026 KARAR:** Yasin "Üç Aldanış" Blender filmini Qabas Anime ile kıyasladı: "Bizimki ilkokul 1, o üniversite". Blender kukla tarzı BIRAKILDI; `uc-aldanis` yayınlanmaz. Örnek hedef: youtube.com/@qabasanime (tek kişi; yüzlerce hareketli klip; olay merkezli konu, soruyla açılış, kaynak ve sıhhat derecesi, peygamberler yalnız ışık). Konu kavram değil OLAY olmalı.

## Qabas Anime çözümlemesi (25.12.2026, 8 bölüm, `video_coz.py`, ham çözümler `konular/ornek/qabas/`)
Çekim 2,5-3,5 sn (bizde 6,8) · kamera %68-96 sabit, karede tek küçük hareket · göz/el/ayak ayrıntısı %10-27 (bizde 0) · soğuk açılış = en gergin an + tek soru, sonra başlık · âyet dorukta/kapanışta · son bölüm bugünün insanına köprü · geçiş düz kesme · önce iz sonra kendisi · tepki çekimi · erdem hareketle. Konu bilinen büyük kıssa/olay. Yüz: peygamber ve büyük sahabi yüzü ışık ya da gölge.
Kurallar: ilk 30 sn'de ≥10 çekim; her 3 çekimden 1'i ayrıntı; sabit kamera; başlıkta insan + gerilim; son 10 sn bugüne bağlanır; kaynak + sıhhat derecesi.

## Anime yöntemi (25.12.2026, `anime/`): çizilmiş kare + kodla hareket
- Kareler: `anime/<ad>-kare.json` → "Anime kareleri" iş akışı (Gemini 2K, ilk kare üslup ve kişi örneği; kare ~0,05 $). `duzen` alanı kareyi düzenletir (kişiyi silip temiz arka plan).
- Hareket: `anime/canli.py` (video modeli yok). `kes` kişiyi arka plandan ayırıp tek başına oynatır; `it`, `kumas`, `pirilti`, `isik`, `alev`, `toz`, `sars`; kamera sabit, kesme kamera anahtarında ani sıçrama.
- Film: `anime/<ad>-film.json` → "Anime filmi" iş akışı → Telegram. Kontrol kareleri `anime-kare` dalında `kontrol/`.
- Ders: ücretsiz FLUX 45 sn'de bir küçük kare veriyor, kişi tutmuyor. Diyanet meali birden çok âyeti kapsayabiliyor, yazım hatası taşıyabiliyor: ekrana gitmeden okunur.
- Sınır: konuşan yüz, koşu, dövüş, kalabalık bu yolla yapılmaz; gerekirse yalnız o çekim video modeline gider (Kara Sicil ölçümü: Wan 3.0, 0,05 $/sn; MiniMax H3 eylemde figürü bozdu).
