"""Bir bölüm dosyasından (bolum.json) dikey videoyu kurar.

Kullanım:  python3 kurgu.py bolumler/ebu-talha/bolum.json cikti.mp4 [--onizleme 3.0 12.5]

bolum.json alanları (örnek: deneme/bolum.json):
  ayet        : [sure, ayet] — metin ve meal kütüphanedeki Kur'an verisinden okunur, elle yazılmaz
  cumleler    : [{id, metin, kaynak?, altyazi?, bekle?}]
  planlar     : [{gorsel | kart, cumle: [id...], hareket?, huzme?, sure?}]
  ses         : (isteğe bağlı) {dosya, zamanlar: {cumle_id: [bas, bit]}} — yoksa süre kelime sayısından tahmin edilir
  tilavet     : (isteğe bağlı) {dosya, okuyucu}

Görüntü modeli asla yazı üretmez: ayet, meal, altyazı ve kaynak rozeti burada bindirilir.
"""
from __future__ import annotations

import gzip
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from derinlik import derinlik as derinlik_bul
from hareket import Ayar, Hareket

W, H, FPS = 1080, 1920, 30
KOK = os.path.dirname(os.path.abspath(__file__))
KURAN = os.environ.get("KURAN_VERISI", os.path.join(KOK, "kuran", "kuran.jsonl.gz"))
F_KALIN = os.path.join(KOK, "fonts/Inter-Bold.otf")
F_ORTA = os.path.join(KOK, "fonts/Inter-Medium.otf")
F_SERIF = os.path.join(KOK, "fonts/DejaVuSerif.ttf")
F_KURAN = os.path.join(KOK, "fonts/AmiriQuran.ttf")
F_KLASIK = os.path.join(KOK, "fonts/Lora_600SemiBold.ttf")          # "klasik" üslup: tırnaklı altyazı
F_KLASIK_I = os.path.join(KOK, "fonts/Lora_500Medium_Italic.ttf")
KREM, ALTIN, KAHVE = (248, 238, 218), (220, 194, 131), (81, 65, 40)

# Sakin anlatım ritmi (pilot sonrası karar): ses yokken süre tahmini
SN_KELIME, SN_PARCA, SN_CUMLE_SONU, SN_ARA, GECIS = 0.43, 0.08, 0.30, 0.70, 0.7
EN_AZ_OBEK = 0.75                                    # altyazı öbeği ekranda en az bu kadar kalır


def yazi(yol: str, boyut: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(yol, boyut)


def ayet_oku(sure: int, ayet: int) -> dict:
    with gzip.open(KURAN, "rt", encoding="utf-8") as f:
        for satir in f:
            d = json.loads(satir)
            if (d["sure"], d["ayet"]) == (sure, ayet):
                # veri tenvinden sonraki elifi ayrı yazıyor (حَسَنࣰ ا); ekranda bitişik olmalı (25.12.2026)
                d["arapca"] = re.sub("([\u08f0-\u08f2]) \u0627(?=[\\s\u06d6-\u06ed]|$)", "\\1\u0627", d["arapca"])
                return d
    raise SystemExit(f"ayet bulunamadı: {sure}:{ayet}")


# ------------------------------------------------------------ zaman çizelgesi
def parcala(metin: str) -> list[str]:
    """Cümleyi 3-4 kelimelik altyazı öbeklerine böler. Kısa cümle bölünmez; tek kelimelik öbek kalmaz."""
    kelimeler, parcalar, cur = metin.split(), [], []
    if len(kelimeler) <= 4 or len(metin) <= 30:
        return [metin] if metin else []
    for i, k in enumerate(kelimeler):
        cur.append(k)
        son = k[-1] in ",.;:!?”" or i == len(kelimeler) - 1
        if len(cur) >= 4 or son or sum(len(x) for x in cur) >= 20:
            parcalar.append(" ".join(cur))
            cur = []
    # Tek kelimelik öbek ekranda yarım saniye bile kalmayabilir: kısa ise bir öncekine eklenir.
    # Uzunsa önceki öbekten son kelime alınır: "gelmez oldu." gibi iki kelimelik bir öbek kalır.
    birlesik: list[str] = []
    for p in parcalar:
        if birlesik and len(p.split()) == 1:
            if len(birlesik[-1]) + len(p) <= 28:
                birlesik[-1] += " " + p
                continue
            onceki = birlesik[-1].split()
            if len(onceki) > 1 and onceki[-1][-1] not in ",;:":
                birlesik[-1] = " ".join(onceki[:-1])
                p = onceki[-1] + " " + p
        birlesik.append(p)
    if len(birlesik) > 1 and len(birlesik[0].split()) == 1:   # baştaki tek kelime ("“Hayır,") sonrakine katılır
        sonraki = birlesik[1].split()
        if len(birlesik[0]) + len(birlesik[1]) <= 32 or len(sonraki) < 3:
            birlesik[1] = birlesik[0] + " " + birlesik[1]
            birlesik.pop(0)
        else:                                                  # uzun öbek ekrana sığmaz: yalnız bir kelime alınır
            birlesik[0] += " " + sonraki[0]
            birlesik[1] = " ".join(sonraki[1:])
    return birlesik



def obek_zamanlari(ps: list[str], bas: float, bit: float, duraklar: list[float]) -> list[tuple[float, float]]:
    """Öbek sınırlarını sese oturtur. Ağırlık okunuşun uzunluğudur (rakamlar, kısaltmalar açılmış hâli);
    noktalama ile biten öbeğin sonu, beklenen yere en yakın gerçek durağa (cümle içi sessizlik) çekilir.
    Ara öbekler iki çapa arasında orantılı dağılır; böylece kayma bir sonraki durakta değil, hiç birikmez."""
    from okunus import okunus
    if not ps:
        return []
    agirlik = [max(len(okunus(p)), 1) for p in ps]
    toplam, sure = sum(agirlik), bit - bas
    sinir = [bas]
    for i in range(1, len(ps)):
        sinir.append(bas + sure * sum(agirlik[:i]) / toplam)
    sinir.append(bit)
    capa = {0: bas, len(ps): bit}
    kullanildi: set[float] = set()
    for i in range(1, len(ps)):
        if ps[i - 1][-1] in ",;:—–" and duraklar:
            yakin = min((d for d in duraklar if d not in kullanildi), key=lambda d: abs(bas + d - sinir[i]), default=None)
            if yakin is not None and abs(bas + yakin - sinir[i]) < max(0.8, 0.25 * sure):
                capa[i] = bas + yakin
                kullanildi.add(yakin)
    while True:
        sirali = sorted(capa)
        for a, b in zip(sirali, sirali[1:]):             # çapalar arasında orantılı dağıt
            w = sum(agirlik[a:b]) or 1
            u = capa[a]
            for k in range(a, b):
                sinir[k] = u
                u += (capa[b] - capa[a]) * agirlik[k] / w
        sinir[len(ps)] = bit
        kisa = [k for k in range(len(ps)) if sinir[k + 1] - sinir[k] < EN_AZ_OBEK]
        # çok kısa kalan öbeğe komşu bir durak çapası varsa o çapa bırakılır, orantıya dönülür
        bos = [i for k in kisa for i in (k, k + 1) if i in capa and 0 < i < len(ps)]
        if not bos:
            break
        del capa[bos[0]]
    return [(sinir[k], sinir[k + 1]) for k in range(len(ps))]

def parcala_klasik(metin: str, sinir: int = 58) -> list[str]:
    """Klasik üslup: cümle iki satırlık tek öbek; uzunsa noktalama yerinden bölünür."""
    metin = " ".join(metin.split())
    if len(metin) <= sinir:
        return [metin]
    for ayrac in ("; ", ": ", "! ", ", "):
        if ayrac in metin:
            orta = len(metin) / 2
            i = min((k for k in range(len(metin)) if metin.startswith(ayrac, k)), key=lambda k: abs(k - orta))
            a, b = metin[:i + 1].strip(), metin[i + 1:].strip()
            if len(a) >= 12 and len(b) >= 12:
                return parcala_klasik(a, sinir) + parcala_klasik(b, sinir)
    k = metin.split()
    yari = len(k) // 2
    return [" ".join(k[:yari]), " ".join(k[yari:])]


def cizelge(bolum: dict) -> tuple[list[dict], list[dict], float]:
    klasik = bolum.get("stil") == "klasik"
    zamanlar = (bolum.get("ses") or {}).get("zamanlar") or {}
    t, cumleler = 0.0, []
    for c in bolum["cumleler"]:
        parcalar = []
        if c["id"] in zamanlar:                       # gerçek ses: süre sesten gelir
            bas, bit = zamanlar[c["id"]]
            ps = (parcala_klasik if klasik else parcala)(c.get("metin") or "")
            duraklar = ((bolum.get("ses") or {}).get("duraklar") or {}).get(c["id"]) or []
            zs = list(obek_zamanlari(ps, bas, bit, duraklar))
            while len(ps) > 1:                           # hâlâ kısa kalan öbek komşusuyla birleşir
                k = min(range(len(ps)), key=lambda j: zs[j][1] - zs[j][0])
                if zs[k][1] - zs[k][0] >= EN_AZ_OBEK:
                    break
                j = k - 1 if k > 0 else k + 1
                a, b = min(j, k), max(j, k)
                ps[a:b + 1] = [ps[a] + " " + ps[b]]
                zs[a:b + 1] = [(zs[a][0], zs[b][1])]
            for p, (u, v) in zip(ps, zs):
                parcalar.append({"metin": p, "bas": u, "bit": v})
            t = bit
        elif c.get("bekle"):
            bas, t = t, t + c["bekle"]
            bit = t
        else:
            bas = t
            for p in (parcala_klasik if klasik else parcala)(c["metin"]):
                dur = SN_KELIME * len(p.split()) + SN_PARCA + (SN_CUMLE_SONU if p[-1] in ".!?:”" else 0)
                parcalar.append({"metin": p, "bas": t, "bit": t + dur})
                t += dur
            t += SN_ARA
            bit = t
        cumleler.append({**c, "bas": bas, "bit": bit, "parcalar": parcalar})
    kimlik = {c["id"]: c for c in cumleler}
    planlar = []
    for p in bolum["planlar"]:
        if "sure" in p:
            bas, t = t, t + p["sure"]
            bit = t
        else:
            bas, bit = kimlik[p["cumle"][0]]["bas"], kimlik[p["cumle"][-1]]["bit"]
        planlar.append({**p, "bas": bas, "bit": bit})
    for i in range(len(planlar) - 1):                    # planlar arasında boşluk kalmasın
        planlar[i]["bit"] = planlar[i + 1]["bas"]
    if planlar:
        planlar[0]["bas"] = 0.0                          # sessiz açılışta ilk görsel ekranda olsun
    return cumleler, planlar, t


# -------------------------------------------------------------------- kartlar
def zemin() -> Image.Image:
    ys = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array([58, 38, 30]) * (1 - ys) + np.array([36, 24, 20]) * ys).repeat(W, axis=1)
    img = Image.fromarray(arr.astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img)
    for ic, kal in ((90, 6), (120, 2), (150, 2)):
        d.rounded_rectangle([ic, ic + 120, W - ic, H - ic - 120], 28, outline=ALTIN, width=kal)
    return img


def satirla(d: ImageDraw.ImageDraw, kelimeler: list[str], fnt, genislik: int, **kw) -> list[str]:
    satirlar, cur = [], []
    for k in kelimeler:
        if cur and d.textlength(" ".join(cur + [k]), font=fnt, **kw) > genislik:
            satirlar.append(" ".join(cur))
            cur = [k]
        else:
            cur.append(k)
    return satirlar + ([" ".join(cur)] if cur else [])


def ayet_karti(bolum: dict) -> Image.Image:
    sure, ayet = bolum["ayet"]
    a = ayet_oku(sure, ayet)
    arapca = a["arapca"].replace("‏", "").strip()
    img = zemin()
    d = ImageDraw.Draw(img)
    kw = dict(direction="rtl", language="ar")
    boyut = 64                                           # Arapça süs ve asıl metin; okunan asıl yazı meal
    while True:                                          # uzun ayette yazı küçülür, taşmaz
        fq = yazi(F_KURAN, boyut)
        satirlar = satirla(d, arapca.split(), fq, 700, **kw)
        fm = yazi(F_SERIF, max(int(boyut * 0.78), 34))
        # Elmalılı metninde «{*}» sonrası açıklamadır, meal değil (14.12.2026: Yûsuf 101 kartı taştı)
        meal = satirla(d, (bolum.get("meal") or a["elmalili"].split("{*}")[0]).strip().split(), fm, 690)
        yuk = len(satirlar) * boyut * 1.92 + 180 + len(meal) * fm.size * 1.5 + 90
        if yuk <= 1250 or boyut <= 40:
            break
        boyut -= 4
    y = (H - yuk) / 2
    for s in satirlar:
        d.text((W / 2, y), s, font=fq, fill=KREM, anchor="ma", **kw)
        y += boyut * 1.92
    y += 110
    d.line([(W / 2 - 120, y), (W / 2 + 120, y)], fill=ALTIN, width=3)
    y += 70
    for s in meal:
        d.text((W / 2, y), s, font=fm, fill=KREM, anchor="ma")
        y += fm.size * 1.5
    d.text((W / 2, y + 40), bolum.get("ayet_etiketi", f"{sure}:{ayet}") + " · Elmalılı meali",
           font=yazi(F_ORTA, 34), fill=ALTIN, anchor="ma")
    return img


def _seri_adi(seri: str) -> str:
    try:
        s = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "konular", "seriler.json"),
                           encoding="utf-8"))["seriler"].get(seri)
        ad = s.get("ad") if isinstance(s, dict) else s
    except Exception:
        ad = None
    if seri == "ozel" or not seri:
        return "Zâviye"
    return ad or seri


def _sar(d, metin: str, fnt, genislik: float) -> list[str]:
    """Satırı genişliğe sığdırır; önce « · » ayraçlarından böler, kelimeden bölmek son çaredir."""
    if " · " in metin and d.textlength(metin, font=fnt) > genislik:
        out, cur = [], ""
        for p in metin.split(" · "):
            aday = f"{cur} · {p}" if cur else p
            if cur and d.textlength(aday, font=fnt) > genislik:
                out.append(cur)
                cur = p
            else:
                cur = aday
        return [s for p in out + [cur] for s in _sar(d, p, fnt, genislik)]
    satirlar, cur = [], ""
    for k in metin.split():
        aday = f"{cur} {k}" if cur else k
        if cur and d.textlength(aday, font=fnt) > genislik:
            satirlar.append(cur)
            cur = k
        else:
            cur = aday
    return satirlar + ([cur] if cur else [])


def son_kart(bolum: dict) -> Image.Image:
    """Kapanış kartı: seri adı, alt başlık, kaynaklar. Her şey çerçevenin iç kenarı (x 150-930) içinde kalır."""
    img = zemin()
    d = ImageDraw.Draw(img)
    GEN, UST, ALT = 700, 300, 1620
    for boyut in range(34, 21, -2):
        fnt = yazi(F_ORTA, boyut)
        ham = bolum.get("kaynak_satirlari", [])
        if boyut > 30 and any(d.textlength(k, font=fnt) > GEN for k in ham):
            continue                                   # önce küçült; satırı bölmek son çare
        kaynak = [s for k in ham for s in _sar(d, k, fnt, GEN)]
        adim = boyut * 1.5
        baslik_fnt, alt_fnt = yazi(F_KALIN, 64 if boyut >= 30 else 56), yazi(F_ORTA, 42 if boyut >= 30 else 38)
        alt = _sar(d, bolum.get("alt_baslik", ""), alt_fnt, GEN)
        yuk = 80 + len(alt) * alt_fnt.size * 1.3 + 60 + len(kaynak) * adim
        if yuk <= ALT - UST:
            break
    y = UST + (ALT - UST - yuk) / 2
    d.text((W / 2, y + 40), _seri_adi(bolum.get("seri", "")), font=baslik_fnt, fill=KREM, anchor="mm")
    y += 80
    for s in alt:
        d.text((W / 2, y + alt_fnt.size * 0.65), s, font=alt_fnt, fill=ALTIN, anchor="mm")
        y += alt_fnt.size * 1.3
    y += 60
    for s in kaynak:
        d.text((W / 2, y + adim / 2), s, font=fnt, fill=KREM, anchor="mm")
        y += adim
    return img


def altyazi(metin: str) -> Image.Image:
    boyut = 80
    olc = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    fnt = yazi(F_KALIN, boyut)
    while olc.textlength(metin, font=fnt) > 940 and boyut > 48:
        boyut -= 4
        fnt = yazi(F_KALIN, boyut)
    ov = Image.new("RGBA", (W, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    kelimeler = metin.split()
    x = (W - d.textlength(metin, font=fnt)) / 2
    bosluk = d.textlength(" ", font=fnt)
    for i, k in enumerate(kelimeler):
        renk = ALTIN if (i == len(kelimeler) - 1 and len(kelimeler) > 1) else KREM
        d.text((x, 110), k, font=fnt, fill=renk, anchor="lm", stroke_width=7, stroke_fill=KAHVE)
        x += d.textlength(k, font=fnt) + bosluk
    return ov


def _golgeli(ov: Image.Image) -> Image.Image:
    """Yazının arkasına yumuşak koyu gölge: açık zeminde de okunur, kalın çizgi gerekmez."""
    from PIL import ImageFilter
    a = ov.getchannel("A").filter(ImageFilter.GaussianBlur(9))
    g = Image.new("RGBA", ov.size, KAHVE + (0,))
    g.putalpha(a.point(lambda v: min(255, int(v * 1.5))))
    return Image.alpha_composite(g, ov)


def altyazi_klasik(metin: str, vurgu: list[str] | None = None) -> Image.Image:
    """Tırnaklı, ortalanmış, en çok iki satır; vurgulanan kelimeler altın."""
    olc = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    vurgu_k = {v.lower() for ifade in (vurgu or []) for v in ifade.split()}
    for boyut in range(66, 40, -4):
        fnt = yazi(F_KLASIK, boyut)
        satirlar = _sar(olc, metin, fnt, 900)
        if len(satirlar) <= 2:
            break
    ov = Image.new("RGBA", (W, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    adim = boyut * 1.28
    y = 130 - adim * (len(satirlar) - 1) / 2
    bosluk = d.textlength(" ", font=fnt)
    for s in satirlar:
        x = (W - d.textlength(s, font=fnt)) / 2
        for k in s.split():
            sade = k.strip(".,;:!?“”\"'()«»").lower()
            renk = ALTIN if sade and (sade in vurgu_k or any(sade.startswith(v) and len(v) > 4 for v in vurgu_k)) else KREM
            d.text((x, y), k, font=fnt, fill=renk, anchor="lm")
            x += d.textlength(k, font=fnt) + bosluk
        y += adim
    return _golgeli(ov)


def kaynak_satiri(metin: str) -> Image.Image:
    fnt = yazi(F_KLASIK_I, 30)
    ov = Image.new("RGBA", (W, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.text((W / 2, 35), metin, font=fnt, fill=KREM + (215,), anchor="mm")
    return _golgeli(ov)


def arapca_ust(metin: str) -> Image.Image:
    """Ayet ya da hadisin asıl ifadesi: sahnenin üstünde altın hat."""
    olc = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    for boyut in range(84, 44, -4):
        fnt = yazi(F_KURAN, boyut)
        satirlar = _sar(olc, metin, fnt, 900)
        if len(satirlar) <= 2:
            break
    adim = boyut * 1.75
    ov = Image.new("RGBA", (W, int(adim * len(satirlar) + 60)), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for i, s in enumerate(satirlar):
        d.text((W / 2, 30 + adim * (i + 0.5)), s, font=fnt, fill=ALTIN, anchor="mm", direction="rtl",
               features=["-liga"] if False else None)
    return _golgeli(ov)


def rozet(metin: str) -> Image.Image:
    fnt = yazi(F_ORTA, 34)
    w = int(ImageDraw.Draw(Image.new("RGB", (8, 8))).textlength(metin, font=fnt)) + 56
    ov = Image.new("RGBA", (w, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle([0, 0, w - 1, 63], 32, fill=(40, 28, 22, 190), outline=ALTIN + (220,), width=2)
    d.text((w / 2, 32), metin, font=fnt, fill=KREM, anchor="mm")
    return ov



# ------------------------------------------------- kodla canlandırılan kartlar
# Bilgi sahneleri görsel modeli çağırmaz: harita ve alıntı kodla çizilir, her karede canlanır.
# Maliyetleri sıfır, yazıları her zaman keskin ve doğru.
KIYI = [(34.4, 32.0), (34.9, 29.5), (35.69, 27.35), (36.47, 26.23), (37.27, 25.05), (38.06, 24.09),
        (39.03, 22.80), (39.17, 21.49), (40.27, 20.15), (41.0, 19.0), (42.6, 16.0), (43.4, 12.6)]   # Kızıldeniz doğu kıyısı (temsilî)


def _yumusak(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def harita_karti(p: dict):
    """p: {"kart":"harita","noktalar":[{"ad","enlem","boylam"}],"rota":[ad, ad],"baslik":?}
    Döner: (u, sn) -> kare. Rota çizgisi ilk %55'te çizilir, varış noktası atar."""
    nok = {n["ad"]: n for n in p["noktalar"]}
    boy = [n["boylam"] for n in p["noktalar"]]
    en = [n["enlem"] for n in p["noktalar"]]
    b0, b1 = min(boy) - 1.6, max(boy) + 1.6
    orta = (min(en) + max(en)) / 2
    olcek = 640 / (b1 - b0)                               # piksel / derece; harita çerçevenin içinde kalır
    def xy(boylam: float, enlem: float) -> tuple[float, float]:
        return 220 + (boylam - b0) * olcek, 760 - (enlem - orta) * olcek * 1.1
    taban = zemin()
    deniz = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(deniz)
    kiyi = [xy(b, e) for b, e in KIYI]
    dd.polygon([(-2000, kiyi[0][1])] + kiyi + [(-2000, kiyi[-1][1])], fill=(24, 33, 40, 255))
    for e in range(int(orta) - 8, int(orta) + 9, 2):     # silik enlem çizgileri
        y = xy(b0, e)[1]
        dd.line([(0, y), (W, y)], fill=(243, 234, 219, 22), width=1)
    dd.line(kiyi, fill=ALTIN + (150,), width=3)
    maske = Image.new("L", (W, H), 0)                     # deniz ve çizgiler yalnız iç çerçevede
    ImageDraw.Draw(maske).rounded_rectangle([152, 272, W - 152, H - 272], 26, fill=255)
    taban.paste(deniz, (0, 0), Image.fromarray(np.minimum(np.asarray(maske), np.asarray(deniz.getchannel("A")))))
    d = ImageDraw.Draw(taban, "RGBA")
    d.text((W / 2, 420), p.get("baslik", ""), font=yazi(F_KALIN, 58), fill=KREM, anchor="mm")
    d.text((W - 190, 1610), "Temsilî harita", font=yazi(F_ORTA, 28), fill=(205, 184, 154), anchor="rm")
    for kb, ke in KIYI:                                   # etiket, denizin çerçeve içinde yeterince geniş yerine
        kx, ky = xy(kb, ke)
        if 330 < ky < H - 330 and kx - 152 > 190:
            d.text(((152 + kx) / 2, ky), "Kızıldeniz", font=yazi(F_ORTA, 30), fill=(150, 165, 170), anchor="mm")
            break
    for n in p["noktalar"]:                               # rota dışındaki noktalar silik yön işareti
        if n["ad"] not in p["rota"]:
            q = xy(n["boylam"], n["enlem"])
            d.ellipse([q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7], fill=(205, 184, 154, 150))
            d.text((q[0], q[1] + 40), n["ad"], font=yazi(F_ORTA, 32), fill=(205, 184, 154, 170), anchor="ms")
    a, b = nok[p["rota"][0]], nok[p["rota"][1]]
    pa, pb = xy(a["boylam"], a["enlem"]), xy(b["boylam"], b["enlem"])
    fnt = yazi(F_KALIN, 46)

    def ciz(u: float, sn: float) -> np.ndarray:
        img = taban.copy()
        k = ImageDraw.Draw(img, "RGBA")
        r = _yumusak(u / 0.55)
        uc = (pa[0] + (pb[0] - pa[0]) * r, pa[1] + (pb[1] - pa[1]) * r)
        n = 40                                            # kesik çizgi
        for i in range(n):
            t0, t1 = i / n, (i + 0.55) / n
            if t0 > r:
                break
            t1 = min(t1, r)
            k.line([(pa[0] + (pb[0] - pa[0]) * t0, pa[1] + (pb[1] - pa[1]) * t0),
                    (pa[0] + (pb[0] - pa[0]) * t1, pa[1] + (pb[1] - pa[1]) * t1)], fill=ALTIN, width=6)
        for ad, q, gor in ((a["ad"], pa, 1.0), (b["ad"], pb, _yumusak((u - 0.5) / 0.15))):
            if gor <= 0:
                continue
            al = int(255 * gor)
            k.ellipse([q[0] - 14, q[1] - 14, q[0] + 14, q[1] + 14], fill=ALTIN + (al,))
            k.text((q[0], q[1] - 44), ad, font=fnt, fill=KREM + (al,), anchor="ms")
        if r < 1:
            k.ellipse([uc[0] - 9, uc[1] - 9, uc[0] + 9, uc[1] + 9], fill=KREM)
        else:                                             # varış noktası halka halka atar
            f = (sn * 0.9) % 1.0
            rr = 16 + 46 * f
            k.ellipse([pb[0] - rr, pb[1] - rr, pb[0] + rr, pb[1] + rr], outline=ALTIN + (int(200 * (1 - f)),), width=4)
        return np.asarray(img)
    return ciz


def alinti_karti(p: dict):
    """p: {"kart":"alinti","metin":"...","kaynak":"..."}. Kelimeler sırayla belirir (ilk %60)."""
    taban = zemin()
    d = ImageDraw.Draw(taban)
    boyut = 74
    while True:
        fnt = yazi(F_SERIF, boyut)
        satirlar = satirla(d, p["metin"].split(), fnt, 760)
        if len(satirlar) * boyut * 1.45 <= 760 or boyut <= 44:
            break
        boyut -= 4
    d.text((W / 2, 560), "“", font=yazi(F_SERIF, 220), fill=ALTIN, anchor="mm")
    yuk = len(satirlar) * boyut * 1.45
    y0 = 960 - yuk / 2
    konum, sira = [], 0
    for si, sat in enumerate(satirlar):
        x = (W - d.textlength(sat, font=fnt)) / 2
        for kel in sat.split():
            konum.append((x, y0 + si * boyut * 1.45, kel, sira))
            x += d.textlength(kel + " ", font=fnt)
            sira += 1
    kaynak_y = y0 + yuk + 90
    d.line([(W / 2 - 90, kaynak_y - 30), (W / 2 + 90, kaynak_y - 30)], fill=ALTIN, width=3)
    d.text((W / 2, kaynak_y + 20), p.get("kaynak", ""), font=yazi(F_ORTA, 36), fill=ALTIN, anchor="mm")
    toplam = max(sira, 1)

    def ciz(u: float, sn: float) -> np.ndarray:
        img = taban.copy()
        k = ImageDraw.Draw(img, "RGBA")
        for x, y, kel, i in konum:
            g = _yumusak((u / 0.6 - i / toplam) * toplam / 3)
            if g > 0:
                k.text((x, y + (1 - g) * 12), kel, font=fnt, fill=KREM + (int(255 * g),), anchor="la")
        return np.asarray(img)
    return ciz

# --------------------------------------------------------------------- kurgu
SIRA = ["yaklas", "saga", "yuksel", "sola", "capraz", "uzaklas"]


def gorsel_yukle(yol: str) -> np.ndarray:
    """Görseli 9:16'ya ortadan kırpar ve 1080x1920'ye getirir."""
    im = Image.open(yol).convert("RGB")
    oran = W / H
    if im.width / im.height > oran:
        yeni = int(im.height * oran)
        im = im.crop(((im.width - yeni) // 2, 0, (im.width - yeni) // 2 + yeni, im.height))
    else:
        yeni = int(im.width / oran)
        im = im.crop((0, (im.height - yeni) // 2, im.width, (im.height - yeni) // 2 + yeni))
    return np.asarray(im.resize((W, H), Image.LANCZOS))


def alinti_cumleleri(planlar: list[dict]) -> set[str]:
    """Alıntı kartındaki cümleler: metin kartta yazılı, altyazı tekrar etmez."""
    return {cid for p in planlar if p.get("kart") == "alinti" for cid in p.get("cumle") or []}


def hazirla(bolum: dict, klasor: str):
    cumleler, planlar, toplam = cizelge(bolum)
    for i, p in enumerate(planlar):
        if p.get("kart") == "ayet":
            p["sabit"] = np.asarray(ayet_karti(bolum))
        elif p.get("kart") == "son":
            p["sabit"] = np.asarray(son_kart(bolum))
        elif p.get("kart") == "harita":
            p["canli"] = harita_karti(p)
        elif p.get("kart") == "alinti":
            p["canli"] = alinti_karti(p)
        else:
            g = gorsel_yukle(os.path.join(klasor, p["gorsel"]))
            dyol = os.path.join(klasor, p["derinlik"]) if p.get("derinlik") else None
            if dyol and os.path.exists(dyol):
                d = np.asarray(Image.open(dyol).convert("L").resize((W, H))).astype(np.float32) / 255
            else:
                d, _ = derinlik_bul(g)
            p["motor"] = Hareket(g, d, Ayar(hareket=p.get("hareket", SIRA[i % len(SIRA)]),
                                             genlik=float(p.get("genlik", bolum.get("genlik", 1.0))),
                                             hüzme=p.get("huzme", 0.0), isik_x=p.get("isik_x", 0.75),
                                             isik_y=p.get("isik_y", 0.25), tohum=7 + i))
    kartta = alinti_cumleleri(planlar)
    if bolum.get("stil") == "klasik":
        yazilar = [(pr["bas"], pr["bit"], altyazi_klasik(pr["metin"], c.get("vurgu")))
                   for c in cumleler if c.get("altyazi", True) and c["id"] not in kartta for pr in c["parcalar"]]
        kartli = {cid for p in planlar if p.get("kart") for cid in p.get("cumle") or []}
        rozetler = [(c["bas"], c["bit"], kaynak_satiri(c["kaynak"]), Y_KAYNAK)
                    for c in cumleler if c.get("kaynak") and c["id"] not in kartli]
        rozetler += [(c["bas"], c["bit"] + 0.6, arapca_ust(c["arapca"]), Y_ARAPCA)
                     for c in cumleler if c.get("arapca")]
        if bolum.get("bolum_rozeti"):                 # dizi bölümü: baştan sona üstte görünür (Yasin 12.12.2026)
            r = rozet(bolum["bolum_rozeti"])
            r = r.resize((int(r.width * 1.3), int(r.height * 1.3)), Image.LANCZOS)
            # ayet ve son kartında görünmez (14.12.2026: rozet ayet kartındaki Arapçanın üstüne biniyordu)
            bas = 0.0
            for p in sorted((p for p in planlar if p.get("kart")), key=lambda p: p["bas"]):
                if p["bas"] > bas:
                    rozetler.append((bas, p["bas"], r, Y_BOLUM))
                bas = max(bas, p["bit"])
            if bas < toplam:
                rozetler.append((bas, toplam + 60, r, Y_BOLUM))
        return cumleler, planlar, toplam, yazilar, rozetler
    yazilar = [(pr["bas"], pr["bit"], altyazi(pr["metin"]))
               for c in cumleler if c.get("altyazi", True) and c["id"] not in kartta for pr in c["parcalar"]]
    rozetler = [(c["bas"], c["bit"], rozet(c["kaynak"])) for c in cumleler if c.get("kaynak")]
    return cumleler, planlar, toplam, yazilar, rozetler


def belir(t: float, bas: float, bit: float, sure: float) -> float:
    """Girişte ve çıkışta 0-1 arası yumuşak görünürlük."""
    x = min((t - bas) / sure, (bit - t) / (sure * 0.6), 1.0)
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def soluk(ov: Image.Image, a: float) -> Image.Image:
    if a >= 0.999:
        return ov
    return ov.getchannel("A").point(lambda v: int(v * a))


def plan_karesi(p: dict, t: float) -> np.ndarray:
    if "sabit" in p:
        return p["sabit"]
    if "canli" in p:
        sure = max(p["bit"] - p["bas"], 0.1)
        return p["canli"](min(max((t - p["bas"]) / sure, 0.0), 1.0), max(t - p["bas"], 0.0))
    sure = max(p["bit"] - p["bas"], 0.1) + GECIS          # erime boyunca hareket sürsün
    return p["motor"].kare((t - p["bas"]) / sure, t - p["bas"])


_y = np.linspace(-1, 1, 340)[:, None, None]
BANT = (0.38 * np.cos(_y * np.pi / 2) ** 2).astype(np.float32)   # ortada %38, kenarlarda 0


Y_KAYNAK, Y_ARAPCA = 1215, 250                       # klasik üslupta kaynak satırı ve Arapça üst yazı
Y_BOLUM = 160                                         # dizi bölüm rozeti (Arapça üst yazının üstünde)


def kare(t: float, planlar, yazilar, rozetler) -> Image.Image:
    i = max(k for k, p in enumerate(planlar) if p["bas"] <= t + 1e-9)
    p = planlar[i]
    k = plan_karesi(p, t)
    if i > 0 and t - p["bas"] < GECIS:
        a = (t - p["bas"]) / GECIS
        once = plan_karesi(planlar[i - 1], t)
        k = (once.astype(np.float32) * (1 - a) + k.astype(np.float32) * a).astype(np.uint8)
    for bas, bit, ov in yazilar:                          # altyazı bandı hafifçe koyulaşır: açık zeminde de okunur
        if bas <= t < bit:
            y0 = int(H * 0.55) - 110 - 60
            k = k.astype(np.float32)
            k[y0:y0 + BANT.shape[0]] *= 1 - BANT * belir(t, bas, bit, 0.14)
            k = k.astype(np.uint8)
            break
    img = Image.fromarray(k)
    konanlar = set()
    for r in rozetler:
        bas, bit, ov = r[:3]
        y = r[3] if len(r) > 3 else 1430
        if bas <= t < bit and y not in konanlar:
            konanlar.add(y)
            a = belir(t, bas, bit, 0.35 if y != Y_ARAPCA else 0.6)
            img.paste(ov, ((W - ov.width) // 2, y), soluk(ov, a))
    for bas, bit, ov in yazilar:
        if bas <= t < bit:
            a = belir(t, bas, bit, 0.14)
            # öbek belirirken birkaç piksel yükselir: yazı "patlamaz", yerine oturur
            img.paste(ov, (0, int(H * 0.55) - 110 + int(round((1 - a) * 14))), soluk(ov, a))
            break
    return img



def ses_duzeyi(yol: str, hedef: float = -14.0, tepe: float = -1.5) -> str:
    """İki geçişli loudnorm: önce ölçer, sonra ölçülen değerlerle doğrusal düzeltir. Tek geçiş,
    sessiz aralıkları ve tilaveti olan kayıtlarda hedefin 2-3 dB altında kalıyordu."""
    import json as _json
    import subprocess as _sp
    c = _sp.run(["ffmpeg", "-hide_banner", "-i", yol, "-af",
                 f"loudnorm=I={hedef}:TP={tepe}:LRA=11:print_format=json", "-f", "null", "-"],
                capture_output=True, text=True)
    try:
        m = _json.loads(c.stderr[c.stderr.rindex("{"):c.stderr.rindex("}") + 1])
        return (f"loudnorm=I={hedef}:TP={tepe}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
                f"linear=true")
    except (ValueError, KeyError):
        return f"loudnorm=I={hedef}:TP={tepe}:LRA=11"

def kur(bolum: dict, klasor: str, cikti: str, onizleme: list[float] | None = None) -> dict:
    """Videoyu kurar. Dönen: {"sure", "cumleler", "planlar"}; onizleme verilirse yalnız o anların karesi yazılır."""
    cumleler, planlar, toplam, yazilar, rozetler = hazirla(bolum, klasor)
    print(f"toplam {toplam:.1f} sn, {len(planlar)} plan, {len(yazilar)} altyazı öbeği", flush=True)
    bilgi = {"sure": toplam, "cumleler": cumleler, "planlar": planlar}
    if onizleme is not None:
        bilgi["kareler"] = []
        for z in onizleme:
            yol = f"{os.path.splitext(cikti)[0]}_{z:06.2f}.jpg"
            kare(float(z), planlar, yazilar, rozetler).save(yol, quality=90)
            bilgi["kareler"].append(yol)
        return bilgi
    ses = (bolum.get("ses") or {}).get("dosya")
    gecici = os.path.splitext(cikti)[0] + ".tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    if ses:                                              # ses videodan kısaysa sonu sessizlikle dolar
        cmd += ["-i", os.path.join(klasor, ses), "-af", f"{ses_duzeyi(os.path.join(klasor, ses))},apad", "-ar", "48000"]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
    if bolum.get("renk") == "karanlik":                 # koyu, soluk renk ve kenar gölgesi (ölüm videosu, 20.12.2026)
        cmd += ["-vf", "eq=brightness=-0.04:saturation=0.62:contrast=1.07,vignette=angle=PI/4.2"]
    cmd += ["-c:v", "libx264", "-crf", "20", "-maxrate", "6M", "-bufsize", "12M", "-preset", "medium",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-t", f"{toplam:.3f}",
            "-movflags", "+faststart", gecici]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(toplam * FPS)
    for i in range(n):
        pr.stdin.write(kare(i / FPS, planlar, yazilar, rozetler).tobytes())
        if i and i % (FPS * 10) == 0:
            print(f"  {i / FPS:.0f}/{toplam:.0f} sn", flush=True)
    pr.stdin.close()
    if pr.wait() != 0:
        raise SystemExit("ffmpeg hata verdi")
    os.replace(gecici, cikti)                            # yarım kalan video asıl adı almaz
    print("yazıldı:", cikti, flush=True)
    return bilgi


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    bolum_yolu, cikti = sys.argv[1], sys.argv[2]
    bolum = json.load(open(bolum_yolu, encoding="utf-8"))
    anlar = [float(z) for z in sys.argv[sys.argv.index("--onizleme") + 1:]] if "--onizleme" in sys.argv else None
    kur(bolum, os.path.dirname(os.path.abspath(bolum_yolu)), cikti, anlar)


if __name__ == "__main__":
    main()
