"""Dizi kapakları (1080x1920). Yazı ortadaki kare alanda durur: Instagram profil ızgarası kenarları kırpar.
Kullanım: python3 kapak.py <kareler klasörü>  → kapak/<bölüm>.jpg"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

KOK = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
KREM, ALTIN = (246, 236, 214), (232, 180, 92)
SERIF, ADI = "Lora_600SemiBold.ttf", "Inter-Medium.otf"


def yazi(ad, boy):
    return ImageFont.truetype(os.path.join(KOK, "fonts", ad), boy)


def aralikli(d, orta, y, metin, f, renk, ara):
    en = sum(d.textlength(c, font=f) for c in metin) + ara * (len(metin) - 1)
    x = orta - en / 2
    for c in metin:
        d.text((x, y), c, font=f, fill=renk, anchor="ls")
        x += d.textlength(c, font=f) + ara


def ciz(k, kareler):
    im = Image.open(os.path.join(kareler, k["kare"] + ".jpg")).convert("RGB")
    olcek = max(W / im.width, H / im.height) * k.get("yakin", 1.0)
    im = im.resize((round(im.width * olcek), round(im.height * olcek)), Image.LANCZOS)
    x = round((im.width - W) * k.get("x", .5))
    y = round((im.height - H) * k.get("y", .5))
    im = ImageEnhance.Brightness(im.crop((x, y, x + W, y + H))).enhance(k.get("isik", 1.0))
    perde = Image.new("L", (1, H))                         # yalnız yazının arkası koyulur
    for j in range(H):
        t = max(0, min(1, (j - 880) / 360))
        perde.putpixel((0, j), round(225 * t * t * (3 - 2 * t)))
    im.paste(Image.new("RGB", (W, H), (10, 12, 20)), (0, 0), perde.resize((W, H)))
    d = ImageDraw.Draw(im)
    boy = 176
    while d.textlength(k["ad"], font=yazi(SERIF, boy)) > 900:
        boy -= 4
    d.text((W / 2, 1345), k["ad"], font=yazi(SERIF, boy), fill=KREM, anchor="ms")
    aralikli(d, W / 2, 1155, f"{k['dizi']} · {k['no']}", yazi("Inter-Bold.otf", 50), ALTIN, 10)
    d.text((W / 2, 1440), k["alt"], font=yazi(ADI, 44), fill=KREM, anchor="ms")
    yol = os.path.join(KOK, "kapak", k["bolum"] + ".jpg")
    im.save(yol, quality=88)
    return yol


if __name__ == "__main__":
    for k in json.load(open(os.path.join(KOK, "kapak", "liste.json"), encoding="utf-8")):
        print(ciz(k, sys.argv[1]))
