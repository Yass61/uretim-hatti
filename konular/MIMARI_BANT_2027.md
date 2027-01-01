# Bant mimarisi: haftada 2 uzun film (öneri, 01.01.2027; Yasin'le konuşulacak, kurulmadı)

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
