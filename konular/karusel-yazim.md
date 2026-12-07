# Zâviye kaydırmalı sayfa (karusel) yazım kuralları

Haftada 1 (Cuma yayını). Video değil; Instagram'da kaydırılan 5-8 sayfa. Amaç: akıcı okunan, kaydedilip paylaşılan içerik.

## Konu türleri (dönüşümlü)
1. **Az bilinen ya da yanlış bilinen bilgiyi düzeltmek** (örn. «Hz. X şöyledir diye bilinir; kaynaklarda şöyle geçer»).
2. **Sahabe hayatından günlük örnek**: bir olay → bugünkü hayatımızla (iş, komşuluk, aile, para, öfke) somut bağ.
Her hafta kuyruktaki konulara (konular/havuz.json, sahabe kuyruğu) ve geçmiş karuseller ile videolara bak; tekrar etme.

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
