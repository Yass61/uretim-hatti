"""Kaydırmalı gönderi (carousel) üretici: konular/karusel/<ad>.json -> cikti/karusel/<ad>/NN.png (1080x1350).

Aynı görsel dil (zemin, altın çerçeve, Amiri Kur'an, serif meal) videolarla uyumludur; yazı kodla çizilir,
görsel üretim modeli kullanılmaz. Ayet metinleri kuran/kuran.jsonl.gz'den gelir (Tanzil + Elmalılı).
  python3 karusel.py konular/karusel/peygambere-itaat.json   (ya da bolumler/<ad>/bolum.json, tur=karusel)
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

import kurgu
from kurgu import ALTIN, F_KURAN, F_ORTA, F_SERIF, F_KALIN, KREM, satirla, yazi

W, H = 1080, 1350


def zemin(no: int, toplam: int) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    ys = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array([58, 38, 30]) * (1 - ys) + np.array([36, 24, 20]) * ys).repeat(W, axis=1)
    img = Image.fromarray(arr.astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img)
    for ic, kal in ((50, 5), (74, 2)):
        d.rounded_rectangle([ic, ic, W - ic, H - ic], 28, outline=ALTIN, width=kal)
    for i in range(toplam):                                     # sayfa noktaları
        x = W / 2 + (i - (toplam - 1) / 2) * 34
        d.ellipse([x - 7, H - 112, x + 7, H - 98], fill=ALTIN if i == no else (95, 75, 60))
    return img, d


def kapak(k: dict, toplam: int) -> Image.Image:
    img, d = zemin(0, toplam)
    d.text((W / 2, 250), k["seri"].split(":")[-1].strip().upper(), font=yazi(F_ORTA, 34), fill=ALTIN, anchor="mm")
    d.line([(W / 2 - 90, 300), (W / 2 + 90, 300)], fill=ALTIN, width=3)
    y = 470
    f = yazi(F_SERIF, 86)
    for s in satirla(d, k["baslik"].split(), f, 820):
        d.text((W / 2, y), s, font=f, fill=KREM, anchor="mm")
        y += 118
    d.text((W / 2, y + 70), k["alt_baslik"], font=yazi(F_ORTA, 40), fill=ALTIN, anchor="mm")
    d.text((W / 2, H - 190), "kaydır  ›", font=yazi(F_ORTA, 36), fill=(170, 150, 120), anchor="mm")
    return img


def ayet(s: dict, no: int, toplam: int) -> Image.Image:
    img, d = zemin(no, toplam)
    sure, a = s["ayet"]
    son = s.get("ayet_son", a)
    parcalar = [kurgu.ayet_oku(sure, i) for i in range(a, son + 1)]
    arapca = " ".join(p["arapca"].replace("‏", "").strip() for p in parcalar)
    meal = " ".join(p["elmalili"].strip() for p in parcalar)
    kw = dict(direction="rtl", language="ar")
    boyut = 60
    while True:
        fq = yazi(F_KURAN, boyut)
        ar = satirla(d, arapca.split(), fq, 820, **kw)
        fm = yazi(F_SERIF, max(int(boyut * 0.62), 30))
        ml = satirla(d, meal.split(), fm, 800)
        fn = yazi(F_ORTA, 38)
        yuk = len(ar) * boyut * 1.9 + 90 + len(ml) * fm.size * 1.5 + 80 + 130
        if yuk <= 920 or boyut <= 36:
            break
        boyut -= 4
    y = 150 + (920 - yuk) / 2 + 40
    for t in ar:
        d.text((W / 2, y), t, font=fq, fill=KREM, anchor="ma", **kw)
        y += boyut * 1.9
    y += 70
    d.line([(W / 2 - 90, y), (W / 2 + 90, y)], fill=ALTIN, width=3)
    y += 50
    for t in ml:
        d.text((W / 2, y), t, font=fm, fill=KREM, anchor="ma")
        y += fm.size * 1.5
    d.text((W / 2, y + 30), s["etiket"], font=yazi(F_KALIN, 38), fill=ALTIN, anchor="ma")
    ny = 1075
    for t in satirla(d, s["not"].split(), fn, 800):
        d.text((W / 2, ny), t, font=fn, fill=(200, 184, 150), anchor="ma")
        ny += 52
    return img


def son(k: dict, no: int, toplam: int) -> Image.Image:
    img, d = zemin(no, toplam)
    d.text((W / 2, 470), "Zâviye", font=yazi(F_SERIF, 110), fill=KREM, anchor="mm")
    d.line([(W / 2 - 90, 560), (W / 2 + 90, 560)], fill=ALTIN, width=3)
    d.text((W / 2, 650), "Kaydet  ·  Paylaş", font=yazi(F_ORTA, 44), fill=ALTIN, anchor="mm")
    d.text((W / 2, 760), "@zaviye.tr", font=yazi(F_ORTA, 40), fill=KREM, anchor="mm")
    ks = k["kaynak_satirlari"] if isinstance(k["kaynak_satirlari"], str) else " · ".join(k["kaynak_satirlari"])
    y = 960
    for t in satirla(d, ks.split(), yazi(F_ORTA, 30), 820):
        d.text((W / 2, y), t, font=yazi(F_ORTA, 30), fill=(170, 150, 120), anchor="mm")
        y += 42
    return img


def _blok(d, kelimeler, fnt, genislik, y, renk, aralik=1.45, **kw):
    for s in satirla(d, kelimeler, fnt, genislik, **kw):
        d.text((W / 2, y), s, font=fnt, fill=renk, anchor="ma", **kw)
        y += fnt.size * aralik
    return y


def _sigdir(d, metin, fk, boyutlar, genislik, yukseklik, aralik=1.45):
    """Metni verilen yüksekliğe sığan en büyük boydan seçer."""
    for b in boyutlar:
        f = yazi(fk, b)
        if len(satirla(d, metin.split(), f, genislik)) * b * aralik <= yukseklik:
            return f
    return yazi(fk, boyutlar[-1])


def metin_sayfasi(s: dict, no: int, toplam: int) -> Image.Image:
    """tur=metin|ornek: üstte küçük etiket, altın çizgi, başlık, gövde, altta kaynak; blok dikeyde ortalanır."""
    img, d = zemin(no, toplam)
    etiket = s.get("etiket") or ("BUGÜN BİZİM HAYATIMIZDA" if s["tur"] == "ornek" else "")
    d.text((W / 2, 200), etiket.upper(), font=yazi(F_ORTA, 32), fill=ALTIN, anchor="mm")
    d.line([(W / 2 - 80, 245), (W / 2 + 80, 245)], fill=ALTIN, width=3)
    fb = _sigdir(d, s["baslik"], F_SERIF, [72, 64, 56, 48], 820, 300, 1.3) if s.get("baslik") else None
    hb = len(satirla(d, s["baslik"].split(), fb, 820)) * fb.size * 1.3 + 50 if fb else 0
    fg = _sigdir(d, s["govde"], F_SERIF, [56, 52, 48, 44, 40, 36, 32], 840, 1000 - 300 - hb)
    hg = len(satirla(d, s["govde"].split(), fg, 840)) * fg.size * 1.45
    y = max(300, 300 + (700 - hb - hg) / 2)
    if fb:
        y = _blok(d, s["baslik"].split(), fb, 820, y, KREM, 1.3) + 50
    _blok(d, s["govde"].split(), fg, 840, y, (236, 224, 200))
    if s.get("kaynak"):
        d.text((W / 2, 1060), s["kaynak"], font=yazi(F_KALIN, 30), fill=ALTIN, anchor="mm")
    return img


def duzeltme_sayfasi(s: dict, no: int, toplam: int) -> Image.Image:
    """tur=duzeltme: «yanlış bilinen» ile «doğrusu» iki bölmede."""
    img, d = zemin(no, toplam)
    d.text((W / 2, 190), "YANLIŞ BİLİNEN", font=yazi(F_KALIN, 32), fill=(214, 140, 120), anchor="mm")
    fy = _sigdir(d, s["yanlis"], F_SERIF, [52, 48, 44, 40, 36], 800, 270)
    _blok(d, s["yanlis"].split(), fy, 800, 250, (225, 205, 190))
    d.line([(150, 570), (W - 150, 570)], fill=ALTIN, width=3)
    d.text((W / 2, 635), "DOĞRUSU", font=yazi(F_KALIN, 32), fill=ALTIN, anchor="mm")
    fd = _sigdir(d, s["dogru"], F_SERIF, [52, 48, 44, 40, 36, 32], 800, 330)
    _blok(d, s["dogru"].split(), fd, 800, 700, KREM)
    if s.get("kaynak"):
        d.text((W / 2, 1060), s["kaynak"], font=yazi(F_KALIN, 30), fill=ALTIN, anchor="mm")
    return img


def soz_sayfasi(s: dict, no: int, toplam: int) -> Image.Image:
    """tur=alinti: tırnak içinde söz, altında kimin sözü / kaynak."""
    img, d = zemin(no, toplam)
    d.text((W / 2, 260), "“", font=yazi(F_SERIF, 180), fill=ALTIN, anchor="mm")
    f = _sigdir(d, s["soz"], F_SERIF, [54, 48, 44, 40, 36], 800, 560, 1.4)
    y = _blok(d, s["soz"].split(), f, 800, 380, KREM, 1.4) + 40
    d.line([(W / 2 - 80, y), (W / 2 + 80, y)], fill=ALTIN, width=3)
    d.text((W / 2, y + 60), s["kaynak"], font=yazi(F_KALIN, 34), fill=ALTIN, anchor="mm")
    return img


def sayfa(s: dict, no: int, toplam: int) -> Image.Image:
    t = s["tur"]
    if t == "ayet":
        return ayet(s, no, toplam)
    if t in ("metin", "ornek"):
        return metin_sayfasi(s, no, toplam)
    if t == "duzeltme":
        return duzeltme_sayfasi(s, no, toplam)
    if t == "alinti":
        return soz_sayfasi(s, no, toplam)
    raise ValueError(f"bilinmeyen sayfa türü: {t}")


def denetle(k: dict) -> list[str]:
    """Kaydırmalı sayfa kuralları: 2-10 sayfa (kapak ve kapanış dahil), her bilgi sayfası kaynaklı, kelime sınırı."""
    sorun = []
    n = len(k.get("slaytlar", []))
    if not 3 <= n <= 8:
        sorun.append(f"{n} içerik sayfası; 3-8 olmalı (kapak ve kapanış ayrıca eklenir)")
    for i, s in enumerate(k.get("slaytlar", []), 1):
        t = s.get("tur")
        if t not in ("ayet", "metin", "ornek", "duzeltme", "alinti"):
            sorun.append(f"sayfa {i}: bilinmeyen tür {t!r}")
            continue
        if t in ("metin", "duzeltme", "alinti") and not s.get("kaynak"):
            sorun.append(f"sayfa {i}: kaynak etiketi yok")
        kelime = len(" ".join(str(s.get(a, "")) for a in ("baslik", "govde", "yanlis", "dogru", "soz")).split())
        if kelime > 60:
            sorun.append(f"sayfa {i}: {kelime} kelime; en çok 60 (tek fikir, okunur boy)")
    for a in ("slug", "seri", "baslik", "alt_baslik", "paylasim_metni", "kaynak_satirlari"):
        if not k.get(a):
            sorun.append(f"{a} alanı yok")
    return sorun


def uret(yol: str, cikti: str = "cikti/karusel") -> list[str]:
    k = json.load(open(yol, encoding="utf-8"))
    toplam = len(k["slaytlar"]) + 2
    kareler = [kapak(k, toplam)] + [sayfa(s, i + 1, toplam) for i, s in enumerate(k["slaytlar"])] + [son(k, toplam - 1, toplam)]
    klasor = os.path.join(cikti, k["slug"])
    os.makedirs(klasor, exist_ok=True)
    yollar = []
    for i, im in enumerate(kareler, 1):
        p = os.path.join(klasor, f"{i:02d}.jpg")
        im.convert("RGB").save(p, quality=93)        # Instagram yalnız JPEG kabul eder
        yollar.append(p)
    return yollar


if __name__ == "__main__":
    print("\n".join(uret(sys.argv[1])))
