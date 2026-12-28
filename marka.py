"""Hesap kapakları (YouTube banner 2560x1440, Facebook 1640x856). Yazı her cihazda görünen orta alanda.
Kullanım: python3 marka.py <kareler klasörü> → varliklar/marka/"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter
from kapak import ALTIN, KOK, KREM, SERIF, aralikli, yazi


def ciz(kare, W, H, alt, ad, y, boy, cikti):
    im = Image.open(kare).convert("RGB")
    h = round(im.width * H / W); ust = round((im.height - h) * y)
    im = im.crop((0, ust, im.width, ust + h)).resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    m = Image.new("L", (W // 8, H // 8), 0)
    ImageDraw.Draw(m).ellipse([W // 8 * .16, H // 8 * .30, W // 8 * .84, H // 8 * .70], fill=150)
    m = m.filter(ImageFilter.GaussianBlur(H // 8 * .09)).resize((W, H), Image.BICUBIC)
    im.paste(Image.new("RGB", (W, H), (10, 12, 20)), (0, 0), m)
    d = ImageDraw.Draw(im); o = H / 2
    aralikli(d, W / 2, o + boy * .12, ad, yazi(SERIF, boy), KREM, boy * .12)
    d.line([W / 2 - boy * .5, o + boy * .42, W / 2 + boy * .5, o + boy * .42], fill=ALTIN, width=max(2, boy // 45))
    d.text((W / 2, o + boy * .88), alt, font=yazi("Inter-Medium.otf", round(boy * .29)), fill=KREM, anchor="ms")
    im.save(os.path.join(KOK, "varliklar", "marka", cikti), quality=92); print(cikti, im.size)


if __name__ == "__main__":
    k = os.path.join(sys.argv[1], "r12.jpg")
    ciz(k, 2560, 1440, "Stories of the Prophet’s Companions and the Qur’an", "ZÂVİYE", .5, 170, "youtube-banner.jpg")
    ciz(k, 1640, 856, "Sahâbe ve Peygamber Hikâyeleri", "ZÂVİYE", .5, 130, "facebook-kapak.jpg")
