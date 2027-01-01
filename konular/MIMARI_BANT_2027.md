# Bant mimarisi: haftada 2 uzun film (01.01.2027 onaylandı: «Mimariyi kur… Haftada 1 ile başlayalım»)

## Ölçüm: zaman nereye gidiyor
| İş | Duvar saati | Makine gerçekten çalıştı |
|---|---|---|
| Furkan 2 (30.12, 12:30-16:25) | 235 dk | 60 dk (%26) |
| Kervan ilk sürüm (31.12, 21:23-22:45) | 82 dk | 28 dk (%34; sohbet ortamındaki çizim hariç) |
- Kare, klip ve ses iş akışları tek kilitte (`concurrency: anime-kare`): biri koşarken ötekiler bekliyor. Kareler tek tek çiziliyor. Kurgu sohbet ortamında, yani sohbet kapalıyken duruyor.
- Kara Sicil (kendi belgesi, OTOMATIK_HAT_DENETIMI_2026-12): istasyon takvimi 61 sa (tahmin), ölçülen işler ~1 sa; 36 saati üç elle istasyon. Tek işçi, seri. KULLANIM_ISRAFI: Kasım'da 201 koşunun 85'i TAMAM değil (42,4 saatin 20,3'ü). 1.169 denetim; tam denetim 10 dk sınırına takılıyor.

## Tasarım
1. Birim film değil SAHNE. 13 dk film ≈ 90 sahne; her sahne ayrı kart: söz, kare, klip, denetim, durum. Biri bozulursa yalnız o yeniden yapılır.
2. Altı istasyon, her an üç film bantta: kaynak+metin → ses+zamanlama → kare → klip+harita → kurgu → denetim+kapak. Kilit film ve sahne başınadır.
3. Ses kareden ÖNCE: süreler baştan bilinir, sonradan yeniden zamanlama yok.
4. Ajanlar: araştırmacı, yazar, kaynak denetçisi (yazarı görmez), sahne yönetmeni, görüntü denetçisi, kurgucu. Kaynak ve metin ajanları aynı anda ayrı filmlerde çalışır.
5. Sürücü: biten iş sıradakini kendisi başlatır; 15 dk'lık yoklama yalnız yedek. Sohbet açık olmasına gerek yok.
6. Takılma kuralı: iki deneme → yedek çözüm (kütüphaneden klip, 3B harita, derinlikli kare). Hiçbir sahne filmi durdurmaz. Hareket %80'in altına düşerse film yayınlanmaz.
7. Denetim ÜÇ tane: kaynak, saygı+görüntü, bütün film. Yeni kapı eklenmez (Kara Sicil dersi).
8. Klip kütüphanesi: çöl, kervan, Mekke, Medine, gece, at, mızrak klipleri etiketlenir; hedef sahnelerin 1/4'ü hazırdan.
9. Yasin: film başına metin onayı + bitmiş film onayı. Onay gelmezse bant öteki filmle sürer, yayın beklemez ama onaysız yayın YOK.
10. Stok: 4 bitmiş film olmadan haftada 2'ye geçilmez.

## Biçim ve maliyet (TAHMİN)
13 dk; 624 sn hareketli, 60 sn'si harita, 1/4'ü kütüphane → ~77 yeni klip, tekrar payıyla 89 × 5 sn. Ayda 8,7 film ≈ 774 klip.
vidIQ: 5 sn = 30 kredi → Max ≈ 200 klip (~2,2 film). Kalan ~574 klip doğrudan arayüzden, klibi 0,20-0,30 $ (fal: H3 Max Turbo / H3) = 115-172 $. Kare ~45 $. Toplam ~210-270 $/ay. vidIQ klipleri bugün yalnız sohbetten başlatılıyor; gece çalışan hat için doğrudan arayüz anahtarı şart. Turbo kalitesi denenmeden seçilmez.

## Geçiş
1-8 Ocak bant + Kervan; 9-15 Ocak 90 sn yatay açılış, kalite kapısı, gerçek süre/maliyet ölçümü; 16 Ocak-6 Şubat stok; 7 Şubat Hz. Ömer (r.a.) filmi; şubatta haftada 1, stok 4 olunca haftada 2 (hedef mart başı).

## Elenen seçenekler
- Kiralık ekran kartı + açık model: klip ucuz ama 5 sn 720p ~9 dk (Wan 2.2 5B, RTX 4090), kurulum ve bakım bizde; kalite düşebilir. Şimdilik hayır.
- Kendi sunucusu: Kara Sicil ve MarketMind ile aynı makine, üçüncü iş sıra yaratır. Hayır.
- Büyük orkestrasyon yazılımı: gerek yok; defter dosyası + Actions yeter.

## Kuruldu (01.01.2027)
`.github/workflows/bant.yml` (tarif adı verilir), `anime/bant.py` (durum = dalda dosya var mı), `anime/ses_bol.py` (tek nefes paragraf → cümle), `anime/klip_uret.py` (Replicate H3-Lite; anahtar REPLICATE_API_TOKEN). Kervan: sesten bitmiş videoya 12 dk 26 sn (ses 4, koyma 1,5, çizim 12 parça ~2, birleştirme ~3); yeniden kurgu 6 dk. Eski yöntem ilk sürüm 82 dk.
KALAN: yatay biçim, araştırma-metin-sahne planı ajanlarının bant girişi, kare/klip görüntü denetimi, klip kütüphanesi etiketi, üç filmin aynı anda denenmesi.
## Maliyet araştırması (01.01.2027) — Max ÖNERİSİ GERİ ALINDI
- H3-Lite 768p resmî 0,04 $/sn (MiniMax, Replicate); H3 0,08. Kie.ai H3 0,04 (aracı; güven denenmedi). vidIQ Max kredisi H3'te ~0,049 $/sn'ye gelir ve yalnız sohbetten çalışır.
- H3 açık ağırlık, kiralık 4090'da klip 0,014-0,026 $ ama lisans çıktının ABD, AB, İngiltere, G. Kore'de gösterilmesine izin vermiyor → KULLANILMAZ (YouTube İngilizce).
- LTX-2.5 açık ağırlık: lisans uygun (<10 mn $), hızlı; kalite H3'ün altında. Yedek seçenek, denenmedi.
- Haftada 1 film (TAHMİN): ~89 klip × 5 sn × 4,33 = ~1.927 sn → 77 $; kare ~22 $; ses birkaç $. Eldeki vidIQ Boost'un ayda 2.000 kredisi ~333 sn karşılar → toplam ~85-100 $/ay.
## Anlatıcı sesi araştırması (konular/ornek/anlatici-sesi; Gemini dinlemesi, kulakla doğrulanmadı)
Ummaz ×2, Bir Kıssa Bir Işık ×2: tek erkek ses, 40-55 yaş, tok; dakikada 99-124 kelime (Türkçeler 102-107); cümle arası 1-2 sn; sözleri rol yapmadan okuyor. Yoran yan: hep aynı ağır, epik ton. Deen Stories ve The Hijazi açılışta anlatıcı kullanmıyor, kişiler konuşuyor. Bizim 2. ses (Umbriel): sıcaklık 8, dramatiklik 5. Yasin'in seçimi: 2.

## Kararlar (01.01.2027 akşam)
- Yasin: Replicate'e GEÇİLMİYOR («gerek yok o zaman geçmeye»); klipler vidIQ'dan, sohbetten başlatılır. Bant'ın klip adımı anahtar olmadığı için atlar.
- Yasin sesi beğenmedi, «patlama var». Sebep: gemini-3.8 WAV veriyor, ses_provasi.gemini ham ses sanıyordu (başta/sonda patlama; 1-4 numaralı ilk örneklerde de vardı); ayrıca tanh ezmesi. İkisi düzeltildi, test var. Yeni örnekler ses-arama-2: 1 Charon, 2 Sadaltager, 3 Rasalgethi, 4 Iapetus, 5 Algenib, 6 Umbriel (eski 2, temiz).

## Ses araştırması 2 (01.01.2027 20:00; 7 Türkçe video daha; toplam 13, açılışında anlatıcı olan 11)
- Hepsi erkek, orta-kalın ses. İki ayrı tarz var: UZUN FİLM belgesel/epik, yavaş (dk'da 42-124 kelime), 1-4 sn es, müzik susunca yükselir (Sözler Köşkü 3,4-4,2 mn; Hayalhanem; Ummaz; Bir Kıssa Bir Işık). KISA VİDEO canlı, 130-165 kelime: İslam Kahramanları 809 bin (sohbet hocası gibi, sözleri canlandırıyor, 165), Nurdan Hatıralar (vaiz, 155), Hurma Gölgesinde 518 bin (sakin-dinî, 130).
- Ortak yoran yan: aynı gerginliğin hiç düşmemesi. Sakin «dede masalı» tarzını kullanan çıkmadı.
- Motor: Edebiyattan Sinemaya açıklamasında «Ses: Gemini TTS» yazıyor (bizimkiyle aynı). Gemini dinleyici o sesi «insan» sandı → «yapay mı» yargısı GÜVENİLMEZ. Dastaan Vibes insan seslendirmen (Jameel Aslam) kullanıyor.
- ElevenLabs anahtarımız 401 (geçersiz/boş). vidIQ'da ElevenLabs sesleri var: 1.000 harf en çok 28 kredi.

- 01.01.2027 22:17: Yasin sohbet tarzı dört örneği de beğenmedi. Körlemesine örnek üretimi durdu; beğendiği bir ses/video örneği istenecek. ElevenLabs denemesi vidIQ'da 14 kredi, bakiye 8.
