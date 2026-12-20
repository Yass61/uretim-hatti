"""Söz kartı: sıcak ışıklı arka plan + kaynaklı kısa söz + tefekkür satırı + ezgi (12-25 sn dikey video).

bolum.json (tur = "soz"):
  soyleyen, soz, kaynak, tefekkur, arkaplan (varliklar/arkaplan/NN.jpg), ezgi (varliklar/ezgi/NN.mp3),
  baslik, paylasim_metni, etiketler, [yayin_zamani]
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
    """Kelime kelime sarar (piksel ölçüsüyle)."""
    satirlar, satir = [], ""
    for k in metin.split():
        aday = (satir + " " + k).strip()
        if font.getlength(aday) <= genislik or not satir:
            satir = aday
        else:
            satirlar.append(satir)
            satir = k
    if satir:
        satirlar.append(satir)
    return satirlar


def sure(b: dict) -> float:
    kelime = len((b["soz"] + " " + b.get("tefekkur", "")).split())
    return float(max(12, min(25, round(kelime / 2.3 + 6))))


def denetle(b: dict) -> list[str]:
    s = []
    for alan in ("soyleyen", "soz", "kaynak", "arkaplan", "ezgi", "baslik"):
        if not b.get(alan):
            s.append(f"{alan} eksik")
    if len(b.get("soz", "").split()) > 40:
        s.append("söz 40 kelimeden uzun")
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

    bloklar = [(f"{b['soyleyen']} şöyle der:", giris, 18),
               ("“" + b["soz"].strip().strip('"“”') + "”", ana, 22)]
    if b.get("tefekkur"):
        bloklar += [("<<SUS>>", tef, 26), (b["tefekkur"], tef, 18)]
    olculu = []
    for metin, f, ara in bloklar:
        satirlar = _sar(metin, f, gen)
        h = f.size * 1.28
        olculu.append((satirlar, f, h, ara))
    toplam = sum(len(s) * h + a * 2 for s, _, h, a in olculu)
    y = (Y - toplam) / 2 - 60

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


def uret(bolum_yolu: str, cikti: str) -> str:
    b = json.load(open(bolum_yolu, encoding="utf-8"))
    os.makedirs(cikti, exist_ok=True)
    katman = os.path.join(cikti, "yazi.png")
    yazi_katmani(b, katman)
    t = sure(b)
    video = os.path.join(cikti, "video.mp4")
    gecici = video[:-4] + "_yapim.mp4"
    n = int(t * 30)
    # Arka plan: çok yavaş yaklaşma (1.00 → 1.06); yazı 0.8 sn'de belirir; ezgi başta yumuşak girer, sonda söner.
    filtre = (f"[0:v]scale=1188:2112,crop=w='1188-108*n/{n}':h='2112-192*n/{n}':x='(in_w-out_w)/2':y='(in_h-out_h)/2',"
              f"scale={G}:{Y},setsar=1,format=yuv420p[a];"
              f"[1:v]format=rgba,fade=in:st=0.8:d=1.4:alpha=1[y];"
              f"[a][y]overlay=0:0:format=auto,fade=out:st={t - 1.2}:d=1.2,format=yuv420p[v];"
              f"[2:a]atrim=0:{t},asetpts=PTS-STARTPTS,afade=in:d=1.5,afade=out:st={t - 2.5}:d=2.5,volume=0.85[s]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-loop", "1", "-framerate", "30", "-t", str(t), "-i", b["arkaplan"],
                    "-loop", "1", "-framerate", "30", "-t", str(t), "-i", katman,
                    "-stream_loop", "-1", "-i", b["ezgi"],
                    "-filter_complex", filtre, "-map", "[v]", "-map", "[s]", "-t", str(t),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", "30",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", gecici], check=True)
    os.replace(gecici, video)
    return video


def akis(yol: str, gonder: bool) -> int:
    b = json.load(open(yol, encoding="utf-8"))
    klasor = os.path.dirname(os.path.abspath(yol))
    ad = os.path.basename(klasor)
    sorun = denetle(b)
    if sorun:
        print("Söz kartı denetimi kaldı:\n- " + "\n- ".join(sorun))
        return 1
    video = uret(yol, os.path.join(klasor, "uretim"))
    print(f"söz kartı hazır: {video} · {sure(b):.0f} sn · maliyet 0 USD")
    if not (gonder and os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID")):
        return 0
    import bekleyen
    import telegram
    aciklama = f"Söz kartı: {b['baslik']}\n{sure(b):.0f} sn · maliyet 0 USD\nKaynak: {b['kaynak']}\n\n{b.get('paylasim_metni', '')}"
    g = telegram.video(video, aciklama, f"v:{ad}") or {}
    mid = (g.get("result") or g).get("message_id") if isinstance(g, dict) else None
    onceki = bekleyen.son_video_mesaji(klasor)
    bekleyen.kayit_yaz(klasor, "video", "bekliyor", mid)
    bekleyen.karar_verildi(onceki)
    if mid:
        bekleyen.sabitle(mid)
    return 0


if __name__ == "__main__":       # python3 soz.py bolumler/<ad>/bolum.json [--gonderme]
    import sys
    raise SystemExit(akis(sys.argv[1], "--gonderme" not in sys.argv))
