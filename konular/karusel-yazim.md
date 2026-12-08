# Zâviye kaydırmalı sayfa (karusel) yazım kuralları

Haftada 1 (Cuma yayını). Video değil; Instagram'da kaydırılan 5-8 sayfa. Amaç: akıcı okunan, kaydedilip paylaşılan içerik.

## Konu türleri (dönüşümlü)
1. **Az bilinen ya da yanlış bilinen bilgiyi düzeltmek** (örn. «Hz. X şöyledir diye bilinir; kaynaklarda şöyle geçer»).
2. **Sahabe hayatından günlük örnek**: bir olay → bugünkü hayatımızla (iş, komşuluk, aile, para, öfke) somut bağ.
KONU: konular/karusel-havuz.json'daki durumu "bekliyor" olan İLK konuyu al (sıra Yasin'in onayıyladır), bitince durum="kullanildi" yap. Havuzdaki kaynak etiketini kütüphanede (hadis/<kitap>.jsonl.gz; 'veride no' ile bul) Arapça ve Türkçe metinden yeniden oku; standart numarayı doğrula. Havuz biterse aynı ölçütle yeni konu seç ve son mesajda «karusel havuzu bitti» de. Geçmiş videolarla tekrar etme.

## ÖNCE TAKVİME BAK
Haftalık konuyu seçmeden önce konular/mubarek-gunler.json'da "tur":"karusel", durumu "bekliyor" ve tarihi bu haftanın Cuması olan konu varsa BU HAFTA onu yaz (havuzdaki sıra bekler). «Paylaşmadan önce» sayfaları: her uydurma/zayıf rivayet ayrı sayfa (duzeltme türü: yanlis = dolaşan mesajın kısa özeti, dogru = «UYDURMA» ya da «ZAYIF» + kimin hükmü + sahih karşılığı), kaynaklar WebFetch/kütüphane ile doğrulanır; kandil ve ibadet küçümsenmez. Yazınca durum="yazildi".

## Mübarek gün sayfası (tur=mubarek)
Konu havuzdaki "oz" ve "kaynak"tır. Akış: kapak → günün/ayın sahih fazileti (1 metin sayfası, kaynaklı) → her zikir ya da ibadet için bir sayfa (alinti: Türkçe okunuş + kısa anlam; kaynak etiketi) → «uydurma tarifler yerine bunlar» notu (sakin, kimseyi suçlamadan) → kapanış. Her hadisi kütüphanede (hadis/<kitap>.jsonl.gz) aç ve doğrula. Kandil ve ibadet küçümsenmez.

## Ayet-tefsir sayfası (tur=ayet-tefsir)
Akış: kapak (soru ya da ayetten çarpıcı söz) → ayet sayfası (Arapça + meal, kuran/kuran.jsonl.gz'den birebir) → ayetin açık anlamı (1 metin sayfası) → Rûhu'l-Beyân'daki incelik (1-2 metin/alıntı sayfası; «Bursevî», «İbn Atâ», «büyükler» diye sahibini an) → «Bugün bizim hayatımızda» → kapanış. Kaynak: scripts/ara.py <ayet> --ayet --eser ruhul-beyan ile tefsiri oku; incelik metinde birebir olmalı. Derinlik kuralındaki öncesi/sonrası şartı bu türde aranmaz; yerine ayetin bağlamı ve inceliğin bugüne anlamı yeter.

## Derinlik kuralı (Yasin 07.12.2026: «senaryo ve hikâye olarak yüzeysel olmasın»)
Tek bir güzel davranış ya da tek cümlelik bir söz yetmez; konu bir HİKÂYE taşımalı:
- Öncesi: kişi kim, hangi hâlde, ne yaşıyor (dönem ve yer kaynaktan).
- Dönüm anı: bir olay, bir söz, bir ayet; kişinin içinde ne kırıldı/değişti.
- Sonrası: bu an hayatını nasıl değiştirdi, bedeli ne oldu, kaynakta görülen sonucu.
- Manevi katman: olayın arkasındaki ayet/hadis ya da büyüklerin bu olayla ilgili açıklaması (aynı kaynak ya da Rûhu'l-Beyân, İhyâ, Risâle'deki ilgili bab).
Kaynakta bu katmanlar yoksa (yalnız kısa bir menkıbe varsa) konuyu başka kaynaklarda aynı kişi/olayla zenginleştir; yine de sığ kalıyorsa o konuyu atla, havuzda durum="atlandi" ve nedenini yaz. Uydurma ayrıntıyla derinlik kurma.

## Kaynak kuralı (video ile aynı)
Her bilgi sayfası kaynak etiketi taşır (ör. «Buhârî, Megâzî 4418»). Kaynak-kütüphanesinde (Yass61/kaynak-kutuphanesi) ve Kur'an verisinde bulamadığın hiçbir ayrıntıyı yazma. Zayıf/uydurma rivayet yok. Emin olmadığın yerde «rivayet edilir» de, ama kaynağını yaz.

## Biçim (konular/karusel/<slug>.json değil; bolumler/<slug>/bolum.json, "tur":"karusel")
Alanlar: tur="karusel", slug (küçük harf-tire), seri, baslik (kapak, soru ya da çarpıcı cümle, en çok ~8 kelime), alt_baslik, paylasim_metni (açıklama; 2-4 cümle, son cümle kaydırmaya/kaydetmeye davet), kaynak_satirlari (liste), etiketler (liste), slaytlar (3-8 adet).
Sayfa türleri (slaytlar[].tur):
- duzeltme: {yanlis, dogru, kaynak}
- metin: {etiket, baslik, govde, kaynak}
- ornek: {baslik, govde}  («Bugün bizim hayatımızda», kaynak gerekmez)
- alinti: {soz, kaynak}  (hadis/sahabe sözü, kısa)
- ayet: {arapca, meal, etiket, not}  (kuran/kuran.jsonl.gz'den birebir)
Kapak ve kapanış sayfası otomatik eklenir. Sayfa başına en çok 60 kelime; tek fikir. Akış: kanca/düzeltme → olay (sahne sahne, dönemi hissettir) → ders → «bugün bizim hayatımızda» → kapanış cümlesi.
Dil: sade Türkçe, kısa cümle, dinleyiciyi o döneme götüren somut ayrıntı (yer, hava, ses, kişi).

## Denetim
python3 -c "import karusel,json;print(karusel.denetle(json.load(open('bolumler/<slug>/bolum.json'))))" boş dönmeli;
python3 karusel.py bolumler/<slug>/bolum.json ile sayfaları çiz ve bak (taşma/kesilme olmasın).
Jüri ve hoca: video senaryosundakiyle aynı (3 Sonnet dinleyici + Opus hoca, veto, en çok 2 tur); özeti bolumler/<slug>/juri.md.
Sonra konular/sira.json'a {"slug", "durum":"yazildi", "seri":"karusel", "gun":"Cuma"} ekle, commit + push.

## Sade dil
konular/sade-dil.md kuralı burada da geçerlidir: dinî terim (selef, ihya, haram ay, ecir, vird…) kullanma ya da aynı cümlede açıkla; âlim adını kim olduğuyla an.
