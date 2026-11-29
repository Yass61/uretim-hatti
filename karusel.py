"""Kaydırmalı gönderi (carousel) üretici: konular/karusel/<ad>.json -> cikti/karusel/<ad>/NN.png (1080x1350).

Aynı görsel dil (zemin, altın çerçeve, Amiri Kur'an, serif meal) videolarla uyumludur; yazı kodla çizilir,
görsel üretim modeli kullanılmaz. Ayet metinleri kuran/kuran.jsonl.gz'den gelir (Tanzil + Elmalılı).
  python3 karusel.py konular/karusel/peygambere-itaat.json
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
    d.text((W / 2, 1010), k["kaynak_satirlari"], font=yazi(F_ORTA, 30), fill=(170, 150, 120), anchor="mm")
    return img


def uret(yol: str, cikti: str = "cikti/karusel") -> list[str]:
    k = json.load(open(yol, encoding="utf-8"))
    toplam = len(k["slaytlar"]) + 2
    kareler = [kapak(k, toplam)] + [ayet(s, i + 1, toplam) for i, s in enumerate(k["slaytlar"])] + [son(k, toplam - 1, toplam)]
    klasor = os.path.join(cikti, k["slug"])
    os.makedirs(klasor, exist_ok=True)
    yollar = []
    for i, im in enumerate(kareler, 1):
        p = os.path.join(klasor, f"{i:02d}.png")
        im.save(p)
        yollar.append(p)
    return yollar


if __name__ == "__main__":
    print("\n".join(uret(sys.argv[1])))
