"""Söz kartı ve ayet kartı: sıcak ışıklı arka plan + kaynaklı kısa söz + tefekkür satırı + ezgi (12-25 sn dikey video).

bolum.json (tur = "soz"):
  soyleyen, soz, kaynak, tefekkur, arkaplan (varliklar/arkaplan/NN.jpg), ezgi (varliklar/ezgi/NN.mp3),
  baslik, paylasim_metni, etiketler, [yayin_zamani]
Ayet kartı (bolum["ayet"] = [sure, ilk, son]): Arapça + meal + nüzul/tefsir notu; ses yalnız tilavet
  (müzik yok), bir kez okunur; okuma süresi uzunsa kalanı sessiz. Alanlar: sure_adi, meal, not_turu, not, kaynak.
Maliyet 0: arka plan ve ezgi kütüphanesi bir kez üretildi (varliklar.py), burada yalnız çizim ve kurgu var.
"""
from __future__ import annotations

import json
import os
import subprocess
import textwrap

from PIL import Image, ImageDraw, ImageFont

G, Y = 1080, 1920
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
KOYU = (48, 29, 16)            # koyu kahve yazı (örnek sayfadaki gibi, açık duvar üstünde)
GOLGE = (255, 238, 210)


def _font(ad: str, boy: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(os.path.join(FONT, ad), boy)


def _sar(metin: str, font, genislik: int) -> list[str]:
    """Kelime kelime sarar (piksel ölçüsüyle); metindeki \n zorunlu satır sonudur."""
    satirlar = []
    for parca in metin.split("\n"):
        satir = ""
        for k in parca.split():
            aday = (satir + " " + k).strip()
            if font.getlength(aday) <= genislik or not satir:
                satir = aday
            else:
                satirlar.append(satir)
                satir = k
        if satir:
            satirlar.append(satir)
    return satirlar


def okuma(b: dict) -> float:
    kelime = len((b.get("meal", "") + " " + b.get("not", "")).split())
    return float(max(14, min(40, round(kelime / 2.4 + 6))))


def ikinci_sure(b: dict) -> float:
    """2. sayfa (açıklama) okuma süresi; açıklama yoksa 0."""
    if not b.get("aciklama"):
        return 0.0
    return float(max(9, min(25, round(len(b["aciklama"].split()) / 2.3 + 3))))


def birinci_sure(b: dict) -> float:
    """1. sayfa. Kartlar ortalama 7 sn izleniyor (30 kart, 02.01.2027 ölçümü); 2. sayfa varsa 1. sayfa kısa tutulur ki sayfa çevrilişi görülsün."""
    iki = bool(b.get("aciklama"))
    if b.get("ayet"):
        return float(max(7, min(20, round(len(b.get("meal", "").split()) / 2.4 + 4))))
    kelime = len((b.get("giris", "") + " " + b["soz"] + " " + b.get("tefekkur", "")).split())
    return float(max(6, min(13, round(kelime / 3.3 + 1.5)))) if iki else float(max(9, min(16, round(kelime / 2.2 + 3))))


def isaret_katmani(b: dict, yol: str) -> None:
    """1. sayfanın altındaki «devamı var» işareti: etiket, ok ve iki sayfa noktası."""
    im = Image.new("RGBA", (G, 190), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = _font("Lora_600SemiBold.ttf", 46)
    metin = (b.get("devam") or ("Tefsiri geliyor" if b.get("ayet") else "Açıklaması geliyor"))
    w = f.getlength(metin) + 62
    x = (G - w) / 2
    d.rounded_rectangle([x - 44, 8, x + w + 44, 104], 48, fill=(52, 34, 18, 235), outline=(226, 190, 120, 255), width=3)
    d.text((x, 56), metin, font=f, fill=(250, 232, 196, 255), anchor="lm")
    ox = x + w - 22
    d.line([(ox, 38), (ox + 18, 56), (ox, 74)], fill=(226, 190, 120, 255), width=7, joint="curve")
    for i, dolu in enumerate((True, False)):
        cx = G / 2 - 20 + i * 40
        d.ellipse([cx - 9, 140, cx + 9, 158], fill=(250, 232, 196, 255) if dolu else None, outline=(250, 232, 196, 255), width=3)
    im.save(yol)


def sure(b: dict) -> float:
    if b.get("aciklama"):
        return float(b.get("_sure") or birinci_sure(b) + ikinci_sure(b))
    if b.get("ayet"):
        return float(b.get("_sure") or okuma(b))
    kelime = len((b.get("giris", "") + " " + b["soz"] + " " + b.get("tefekkur", "")).split())
    return float(max(9, min(16, round(kelime / 2.2 + 3))))


def denetle(b: dict) -> list[str]:
    s = []
    if b.get("ayet"):
        for alan in ("sure_adi", "meal", "kaynak", "arkaplan", "baslik"):
            if not b.get(alan):
                s.append(f"{alan} eksik")
        sr, bas, son = b["ayet"]
        if son < bas or son - bas > 4:
            s.append("ayet aralığı hatalı (en çok 5 ayet)")
        if not (b.get("not") or b.get("aciklama")):
            s.append("not ya da açıklama eksik")
        if len(b.get("not", "").split()) > 50:
            s.append("not 50 kelimeden uzun")
        if len(b.get("aciklama", "").split()) > 85:
            s.append("açıklama 85 kelimeden uzun")
        if b.get("arkaplan") and not os.path.exists(b["arkaplan"]):
            s.append(f"arkaplan dosyası yok: {b['arkaplan']}")
        return s
    for alan in ("soyleyen", "soz", "kaynak", "arkaplan", "ezgi", "baslik"):
        if not b.get(alan):
            s.append(f"{alan} eksik")
    if len(b.get("soz", "").split()) > 40:
        s.append("söz 40 kelimeden uzun")
    if len(b.get("aciklama", "").split()) > 85:
        s.append("açıklama 85 kelimeden uzun")
    for alan in ("arkaplan", "ezgi"):
        if b.get(alan) and not os.path.exists(b[alan]):
            s.append(f"{alan} dosyası yok: {b[alan]}")
    return s


def yazi_katmani(b: dict, yol: str) -> None:
    """Saydam 1080x1920 yazı katmanı; okunurluk için arkasına yumuşak koyu bir perde."""
    im = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
    perde = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    gen = 860
    giris = _font("Lora_500Medium_Italic.ttf", 44)
    ana = _font("Lora_600SemiBold.ttf", 60 if len(b["soz"]) < 140 else 52)
    tef = _font("Lora_600SemiBold.ttf", 50)
    kay = _font("Lora_500Medium_Italic.ttf", 34)

    bloklar = ([(b["kanca"], _font("Lora_600SemiBold.ttf", 46), 12)] if b.get("kanca") else []) + [
               (b.get("giris") or f"{b['soyleyen']} şöyle der:", giris, 18),
               ("“" + b["soz"].strip().strip('"“”') + "”", ana, 22)]
    if b.get("tefekkur"):
        bloklar += [("<<SUS>>", tef, 26), (b["tefekkur"], tef, 18)]
    olculu = []
    for metin, f, ara in bloklar:
        satirlar = _sar(metin, f, gen)
        h = f.size * 1.28
        olculu.append((satirlar, f, h, ara))
    toplam = sum(len(s) * h + a * 2 for s, _, h, a in olculu)
    y = (Y - toplam) / 2 - 90

    pd = ImageDraw.Draw(perde)
    pd.rounded_rectangle([(G - gen) / 2 - 50, y - 60, (G + gen) / 2 + 50, y + toplam + 140], 40, fill=(250, 238, 214, 175))
    from PIL import ImageFilter
    perde = perde.filter(ImageFilter.GaussianBlur(28))

    for satirlar, f, h, ara in olculu:
        y += ara
        if satirlar == ["<<SUS>>"]:                       # süs: iki ince çizgi ve ortada küçük baklava
            orta, yy = G / 2, y + h / 2
            for a, b2 in ((orta - 170, orta - 30), (orta + 30, orta + 170)):
                d.line([(a, yy), (b2, yy)], fill=KOYU + (200,), width=3)
            d.polygon([(orta, yy - 14), (orta + 14, yy), (orta, yy + 14), (orta - 14, yy)], fill=KOYU + (230,))
            y += h + ara
            continue
        for s in satirlar:
            w = f.getlength(s)
            x = (G - w) / 2
            d.text((x + 1, y + 2), s, font=f, fill=GOLGE + (120,))
            d.text((x, y), s, font=f, fill=KOYU + (255,))
            y += h
        y += ara
    kaynak = b.get("kaynak_ekran") or b["kaynak"]
    for i, s in enumerate(_sar(kaynak, kay, 900)):
        w = kay.getlength(s)
        d.text(((G - w) / 2 + 1, y + 50 + i * 44 + 2), s, font=kay, fill=GOLGE + (120,))
        d.text(((G - w) / 2, y + 50 + i * 44), s, font=kay, fill=(70, 45, 25, 230))
    Image.alpha_composite(perde, im).save(yol)


def ayet_katmani(b: dict, yol: str) -> None:
    import kurgu
    sr, bas, son = b["ayet"]
    rakam = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
    arapca = " ".join(kurgu.ayet_oku(sr, i)["arapca"].replace("\u200f", "").replace("\u06DE", "").strip() + f"\u00A0\u06DD{str(i).translate(rakam)}"
                      for i in range(bas, son + 1))
    kw = dict(direction="rtl", language="ar")
    olcek = 1.0
    while True:
        im = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        gen = 860
        f_ust = _font("Lora_500Medium_Italic.ttf", int(40 * olcek))
        f_ar = ImageFont.truetype(kurgu.F_KURAN, int(64 * olcek))
        f_meal = _font("Lora_600SemiBold.ttf", int(48 * olcek))
        f_etk = _font("Lora_500Medium_Italic.ttf", int(36 * olcek))
        f_not = _font("Lora_500Medium_Italic.ttf", int(41 * olcek))
        ar = kurgu.satirla(d, arapca.split(" "), f_ar, gen, **kw)
        kunye = f"{b['sure_adi']}, {bas}{'-' + str(son) if son > bas else ''}. ayet"
        bloklar = ([("kanca", _sar(b["kanca"], _font("Lora_600SemiBold.ttf", int(48 * olcek)), gen),
                     _font("Lora_600SemiBold.ttf", int(48 * olcek)), 1.25, 8),
                    ("ust", [kunye], _font("Lora_500Medium_Italic.ttf", int(34 * olcek)), 1.3, 10)]
                   if b.get("kanca") else [("ust", [kunye], f_ust, 1.3, 14)]) + [
                   ("ar", ar, f_ar, 2.1, 30),
                   ("yazi", _sar("“" + b["meal"].strip().strip('"“”') + "”", f_meal, gen), f_meal, 1.28, 20),
                   ]
        if not b.get("aciklama"):
            bloklar += [("sus", ["<<SUS>>"], f_meal, 1.0, 22),
                        ("etk", ["Nüzul sebebi" if b.get("not_turu") == "nüzul" else "Tefsir"], f_etk, 1.3, 8),
                        ("yazi", _sar(b["not"], f_not, gen), f_not, 1.3, 14)]
        toplam = sum(len(sat) * f.size * a + ara * 2 for _, sat, f, a, ara in bloklar)
        if toplam <= 1380 or olcek <= 0.7:
            break
        olcek -= 0.05
    perde = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
    y = (Y - toplam) / 2 - 50
    from PIL import ImageFilter
    ImageDraw.Draw(perde).rounded_rectangle([(G - gen) / 2 - 50, y - 60, (G + gen) / 2 + 50, y + toplam + 130], 40,
                                            fill=(250, 238, 214, 182))
    perde = perde.filter(ImageFilter.GaussianBlur(28))
    for tur, sat, f, a, ara in bloklar:
        y += ara
        h = f.size * a
        if tur == "sus":
            orta, yy = G / 2, y + h / 2
            for x1, x2 in ((orta - 170, orta - 30), (orta + 30, orta + 170)):
                d.line([(x1, yy), (x2, yy)], fill=KOYU + (200,), width=3)
            d.polygon([(orta, yy - 14), (orta + 14, yy), (orta, yy + 14), (orta - 14, yy)], fill=KOYU + (230,))
            y += h + ara
            continue
        for satir in sat:
            if tur == "ar":
                d.text((G / 2 + 1, y + 2), satir, font=f, fill=GOLGE + (120,), anchor="ma", **kw)
                d.text((G / 2, y), satir, font=f, fill=KOYU + (255,), anchor="ma", **kw)
            else:
                renk = (110, 70, 35, 255) if tur in ("ust", "etk") else KOYU + (255,)
                w = f.getlength(satir)
                d.text(((G - w) / 2 + 1, y + 2), satir, font=f, fill=GOLGE + (120,))
                d.text(((G - w) / 2, y), satir, font=f, fill=renk)
            y += h
        y += ara
    kay = _font("Lora_500Medium_Italic.ttf", 32)
    kaynak_satiri = "" if b.get("aciklama") else (b.get("kaynak_ekran") or b["kaynak"])
    for i, satir in enumerate(_sar(kaynak_satiri, kay, 900) if kaynak_satiri else []):
        w = kay.getlength(satir)
        d.text(((G - w) / 2, y + 44 + i * 42), satir, font=kay, fill=(70, 45, 25, 230))
    Image.alpha_composite(perde, im).save(yol)


def aciklama_katmani(b: dict, yol: str) -> None:
    """2. sayfa: konuyu bağlayan açıklama + kaynak (ayet, hadis ya da söz kartı için)."""
    if b.get("ayet"):
        etiket = b.get("aciklama_etiketi") or ("Nüzul sebebi" if b.get("not_turu") == "nüzul" else "Tefsir")
        ust = b["sure_adi"]
    else:
        etiket, ust = b.get("aciklama_etiketi") or "Açıklama", b.get("soyleyen", "")
    olcek = 1.0
    while True:
        im = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        gen = 860
        f_ust = _font("Lora_500Medium_Italic.ttf", int(38 * olcek))
        f_etk = _font("Lora_600SemiBold.ttf", int(50 * olcek))
        f_yazi = _font("Lora_600SemiBold.ttf", int(47 * olcek))
        bloklar = [("ust", [ust], f_ust, 1.3, 10), ("etk", [etiket], f_etk, 1.3, 10),
                   ("sus", ["<<SUS>>"], f_etk, 1.0, 20), ("yazi", _sar(b["aciklama"], f_yazi, gen), f_yazi, 1.32, 14)]
        toplam = sum(len(sat) * f.size * a + ara * 2 for _, sat, f, a, ara in bloklar)
        if toplam <= 1380 or olcek <= 0.85:
            break
        olcek -= 0.05
    perde = Image.new("RGBA", (G, Y), (0, 0, 0, 0))
    y = (Y - toplam) / 2 - 90                            # alttaki Reels yazı alanından uzak
    from PIL import ImageFilter
    ImageDraw.Draw(perde).rounded_rectangle([(G - gen) / 2 - 50, y - 60, (G + gen) / 2 + 50, y + toplam + 130], 40,
                                            fill=(250, 238, 214, 182))
    perde = perde.filter(ImageFilter.GaussianBlur(28))
    for tur, sat, f, a, ara in bloklar:
        y += ara
        h = f.size * a
        if tur == "sus":
            orta, yy = G / 2, y + h / 2
            for x1, x2 in ((orta - 170, orta - 30), (orta + 30, orta + 170)):
                d.line([(x1, yy), (x2, yy)], fill=KOYU + (200,), width=3)
            d.polygon([(orta, yy - 14), (orta + 14, yy), (orta, yy + 14), (orta - 14, yy)], fill=KOYU + (230,))
            y += h + ara
            continue
        for satir in sat:
            renk = (110, 70, 35, 255) if tur == "ust" else KOYU + (255,)
            w = f.getlength(satir)
            d.text(((G - w) / 2 + 1, y + 2), satir, font=f, fill=GOLGE + (120,))
            d.text(((G - w) / 2, y), satir, font=f, fill=renk)
            y += h
        y += ara
    kay = _font("Lora_500Medium_Italic.ttf", 32)
    for i, satir in enumerate(_sar(b.get("kaynak_ekran") or b["kaynak"], kay, 900)):
        w = kay.getlength(satir)
        d.text(((G - w) / 2, y + 44 + i * 42), satir, font=kay, fill=(70, 45, 25, 230))
    Image.alpha_composite(perde, im).save(yol)


def tilavet_sesi(b: dict, cikti: str, hedef=None) -> tuple[str, float]:
    """Ayetleri indirip birleştirir; tilavet bir kez okunur, ayet ortasında kesilmez."""
    import tilavet
    sr, bas, son = b["ayet"]
    okuyucu = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayar.json"),
                             encoding="utf-8"))["tilavet"]["okuyucu"]
    parcalar = []
    for i in range(bas, son + 1):                       # mp3'ler tek tek wav'a çözülür (concat bozuk paket üretmesin)
        mp3 = tilavet.indir(okuyucu, sr, i, os.path.join(cikti, f"t_{sr:03d}{i:03d}.mp3"))
        wav = mp3[:-4] + ".wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "44100", "-ac", "2", wav], check=True)
        parcalar.append(wav)
    liste = os.path.join(cikti, "t_liste.txt")
    sessiz = os.path.join(cikti, "t_ara.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-t", "0.9", sessiz], check=True)
    tek = os.path.join(cikti, "t_tek.wav")
    with open(liste, "w") as f:
        for p in parcalar:
            f.write(f"file '{os.path.abspath(p)}'\nfile '{os.path.abspath(sessiz)}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", liste,
                    tek], check=True)
    uzun = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", tek],
                                capture_output=True, text=True, check=True).stdout)
    b["_tek"] = uzun
    if callable(hedef):
        hedef = hedef(uzun)
    if hedef is None:
        hedef = okuma(b)
    # Tilavet bir kez okunur (Yasin 20.12: tekrar etmesin); okuma süresi daha uzunsa kalan kısım sessiz geçer.
    t = round(max(hedef, uzun + 0.8), 2)
    print(f"[tilavet] {sr}:{bas}-{son} · {len(parcalar)} ayet · {uzun:.1f} sn · video {t:.1f} sn")
    return tek, t


def uret(bolum_yolu: str, cikti: str) -> str:
    b = json.load(open(bolum_yolu, encoding="utf-8"))
    os.makedirs(cikti, exist_ok=True)
    katman = os.path.join(cikti, "yazi.png")
    katman2 = os.path.join(cikti, "yazi2.png") if b.get("aciklama") else None
    if katman2:
        aciklama_katmani(b, katman2)
    t1 = None
    if b.get("ayet"):
        ayet_katmani(b, katman)
        if katman2:                                      # 1. sayfa en az bir tilavet boyu (en çok 18 sn) kalır
            ses, t = tilavet_sesi(b, cikti, hedef=lambda u: max(birinci_sure(b), min(u, 18)) + ikinci_sure(b))
            t1 = max(birinci_sure(b), min(b["_tek"], 18))
        else:
            ses, t = tilavet_sesi(b, cikti)
        b["_sure"] = t
        ses_girdi, ses_filtre = ["-i", ses], f"[2:a]apad,atrim=0:{t},asetpts=PTS-STARTPTS,afade=out:st={t - 0.6}:d=0.6[s]"
    else:
        yazi_katmani(b, katman)
        t = sure(b)
        if katman2:
            t1 = birinci_sure(b)
        ses_girdi = ["-stream_loop", "-1", "-i", b["ezgi"]]
        ses_filtre = f"[2:a]atrim=0:{t},asetpts=PTS-STARTPTS,afade=in:d=1.5,afade=out:st={t - 2.5}:d=2.5,volume=0.85[s]"
    video = os.path.join(cikti, "video.mp4")
    gecici = video[:-4] + "_yapim.mp4"
    n = int(t * 30)
    # Arka plan: çok yavaş yaklaşma (1.00 → 1.06); yazı 0.8 sn'de belirir; 2. sayfa varsa t1'de yumuşak geçiş.
    arka = (f"[0:v]scale=1188:2112,crop=w='1188-108*n/{n}':h='2112-192*n/{n}':x='(in_w-out_w)/2':y='(in_h-out_h)/2',"
            f"scale={G}:{Y},setsar=1,format=yuv420p[a];")
    if katman2:
        isaret = os.path.join(cikti, "isaret.png")
        isaret_katmani(b, isaret)
        # sayfa gözle görülür biçimde çevrilir: 1. sayfa sola çıkar, 2. sayfa sağdan girer
        k = f"if(lt(t,{t1}),0,if(gt(t,{t1}+0.5),1,(1-cos(PI*(t-{t1})/0.5))/2))"
        yazi = (f"[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[y1];[3:v]format=rgba[y2];"
                f"[4:v]format=rgba,fade=in:st=1.2:d=0.4:alpha=1[y3];"
                f"[a][y1]overlay=x='-W*({k})':y=0:format=auto:eval=frame[a1];"
                f"[a1][y3]overlay=x='-W*({k})+9*sin(2*PI*t/1.1)':y=1385:format=auto:eval=frame[a2];"
                f"[a2][y2]overlay=x='W-W*({k})':y=0:format=auto:eval=frame,"
                f"fade=out:st={t - 0.6}:d=0.6,format=yuv420p[v];")
        ek = ["-loop", "1", "-framerate", "30", "-t", str(t), "-i", katman2,
              "-loop", "1", "-framerate", "30", "-t", str(t), "-i", isaret]
    else:
        yazi = (f"[1:v]format=rgba,fade=in:st=0:d=0.3:alpha=1[y];"
                f"[a][y]overlay=0:0:format=auto,fade=out:st={t - 0.6}:d=0.6,format=yuv420p[v];")
        ek = []
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-loop", "1", "-framerate", "30", "-t", str(t), "-i", b["arkaplan"],
                    "-loop", "1", "-framerate", "30", "-t", str(t), "-i", katman,
                    *ses_girdi, *ek,
                    "-filter_complex", arka + yazi + ses_filtre, "-map", "[v]", "-map", "[s]", "-t", str(t),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", "30",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", gecici], check=True)
    os.replace(gecici, video)
    return video


def takvimde_mi(ad: str) -> bool:
    """Bölümün iptal edilmemiş bir gönderisi var mı (yeniden çizilen kart ikinci kez takvime girmesin)."""
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bolumler", ad, "yayin.jsonl")
    return os.path.exists(yol) and any(not json.loads(s).get("iptal") for s in open(yol, encoding="utf-8") if s.strip())


def otomatik_mi() -> bool:
    """ayar.yayin.kart_onay = otomatik: Yasin kartların onaysız çıkmasına izin verdi (29.12.2026)."""
    ayar = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayar.json"), encoding="utf-8"))
    return ayar["yayin"].get("kart_onay") == "otomatik"


def akis(yol: str, gonder: bool) -> int:
    b = json.load(open(yol, encoding="utf-8"))
    klasor = os.path.dirname(os.path.abspath(yol))
    ad = os.path.basename(klasor)
    sorun = denetle(b)
    if sorun:
        print("Söz kartı denetimi kaldı:\n- " + "\n- ".join(sorun))
        return 1
    video = uret(yol, os.path.join(klasor, "uretim"))
    print(f"kart hazır: {video} · maliyet 0 USD")
    if not (gonder and os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID")):
        return 0
    import bekleyen
    import telegram
    tur = "Ayet kartı" if b.get("ayet") else "Söz kartı"
    aciklama = f"{tur}: {b['baslik']}\nmaliyet 0 USD\nKaynak: {b['kaynak']}\n\n{b.get('paylasim_metni', '')}"
    oto = otomatik_mi()
    if oto:                                              # bilgi: kart kendiliğinden takvime girer, tek düğme durdurur
        z = (b.get("yayin_zamani") or "")[:16]
        aciklama = (f"📅 {z[8:10]}.{z[5:7]} {z[11:]} · kendiliğinden yayınlanacak\n" if z else "📅 Kendiliğinden yayınlanacak\n") + aciklama
    g = telegram.video(video, aciklama, f"v:{ad}", telegram.DURDUR if oto else None) or {}
    mid = (g.get("result") or g).get("message_id") if isinstance(g, dict) else None
    onceki = bekleyen.son_video_mesaji(klasor)
    bekleyen.kayit_yaz(klasor, "video", "bekliyor", mid)
    bekleyen.karar_verildi(onceki)
    if mid and not oto:
        bekleyen.sabitle(mid)
    return 0


if __name__ == "__main__":       # python3 soz.py bolumler/<ad>/bolum.json [--gonderme]
    import sys
    raise SystemExit(akis(sys.argv[1], "--gonderme" not in sys.argv))
