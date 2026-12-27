"""Kareleri birleştirir, altyazı ve sesi ekler, denetler. python blender/birlestir.py <kare klasörü> <çıktı.mp4> <film.json> [ses.wav]"""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from PIL import Image, ImageDraw
def altyazilar(F, K):
    """Her söz için öbekler: konuşanın adı (altın) + en çok iki satır. → [(png, bas, bit)]"""
    from kurgu import ALTIN, F_KLASIK, F_KLASIK_I, F_ORTA, KREM, _golgeli, altyazi_klasik, parcala_klasik, yazi
    from okunus import okunus
    o = []
    for i, s in enumerate(F.get("konusma", [])):
        p = s.get("bol") or parcala_klasik(s["metin"], 46); uz = [len(okunus(m)) for m in (s.get("obol") or p)]; top = sum(uz); t = s["bas"]
        for j, m in enumerate(p):
            b = t + (s["bit"] - s["bas"]) * uz[j] / top; im = Image.new("RGBA", (1080, 340), (0, 0, 0, 0)); im.alpha_composite(altyazi_klasik(m), (0, 70))
            if s["ad"]: a = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(a).text((540, 45), s["ad"], font=yazi(F_ORTA, 42), fill="#ffd98a", anchor="mm"); im = Image.alpha_composite(im, _golgeli(a))
            y = f"{K}/alt{i}_{j}.png"; im.save(y); o.append((y, max(0, t - .05), b + (.25 if j == len(p) - 1 else -.06), 1230)); t = b
    for i, s in enumerate(F.get("ust", [])):                         # bölüm başlığı ve kaynak, sahnenin üstünde
        im = Image.new("RGBA", (1080, 340), (0, 0, 0, 0)); a = Image.new("RGBA", im.size, (0, 0, 0, 0)); b_ = s["tur"] == "baslik"
        if "\n" in s["metin"]:                                       # dizi adı büyük, bölüm adı altında
            im = Image.new("RGBA", (1080, 460), (0, 0, 0, 0)); a = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(a); x, y_ = s["metin"].split("\n"); d.text((540, 170), "\u2009".join(x), font=yazi(F_KLASIK, 190), fill=ALTIN, anchor="mm"); d.text((540, 345), y_, font=yazi(F_KLASIK, 62), fill=KREM, anchor="mm")
            y = f"{K}/ust{i}.png"; _golgeli(_golgeli(a)).save(y); o.append((y, s["bas"], s["bit"], 330)); continue
        ImageDraw.Draw(a).text((540, 170), s["metin"], font=yazi(F_KLASIK if b_ else F_KLASIK_I, 58 if b_ else 38), fill=ALTIN if b_ else KREM, anchor="mm")
        y = f"{K}/ust{i}.png"; _golgeli(_golgeli(_golgeli(a)) if b_ else a).save(y); o.append((y, s["bas"], s["bit"], 150 if b_ else 1490))
    if F.get("ayet"): y = f"{K}/ayet.png"; ayet_yazisi(F["ayet"]).save(y); o.append((y, F["ayet"]["bas"], F["ayet"]["bit"], 0))
    return o
def ayet_yazisi(a):
    """Âyetin Arapçası ve meali tek sayfada, göğün üstünde."""
    from kurgu import ALTIN, F_KLASIK, F_KURAN, KREM, _golgeli, satirla, yazi
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); kw = dict(direction="rtl", language="ar"); kisa = len(a["arapca"]) < 110; f, g = yazi(F_KURAN, 70 if kisa else 52), yazi(F_KLASIK, 48 if kisa else 38); y = ust = a.get("yer", 230)
    for s in satirla(d, a["arapca"].replace("\u200f", "").replace("۞", "").strip().split(), f, 860, **kw): d.text((540, y), s, font=f, fill=ALTIN, anchor="ma", **kw); y += 130 if kisa else 98
    y += 80
    for s in satirla(d, (a["meal"] if a["meal"].endswith(")") else a["meal"].rstrip(".") + ".").split(), g, 840): d.text((540, y), s, font=g, fill=KREM, anchor="ma"); y += 66 if kisa else 54
    assert y < 1590, f"âyet yazısı taştı: {y}"
    o = np.zeros((1920, 1080, 4), np.uint8); o[..., :3] = (6, 12, 34); r = np.arange(1920); o[..., 3] = (150 * np.clip((r - ust + 190) / 160, 0, 1) * np.clip((y + 190 - r) / 190, 0, 1)).astype(np.uint8)[:, None]
    return Image.alpha_composite(Image.fromarray(o), _golgeli(im))
def main():
    k, c, F = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8")); ses = sys.argv[4] if len(sys.argv) > 4 else None; n = round(sum(x["sure"] for x in F["cekimler"]) * 24)
    d = sorted(glob.glob(k + "/*.png")); assert len(d) == n, f"eksik kare: {len(d)}/{n}"
    L = [np.asarray(Image.open(x).convert("L").resize((90, 160)), float) for x in d]
    siyah = [i for i, x in enumerate(L) if x.mean() < 12]; patlak = [i for i, x in enumerate(L) if (x > 250).mean() > .05]
    print("ortalama parlaklık", round(np.mean([x.mean() for x in L]), 1), "| siyah", siyah[:5], "| patlak", patlak[:5]); assert not siyah and not patlak, "kare denetimi kaldı"
    A = altyazilar(F, os.path.dirname(os.path.abspath(c))); g = ["-framerate", "24", "-pattern_type", "glob", "-i", k + "/*.png"]
    f = ["[0:v]scale=1080:1920:flags=lanczos,format=gbrp,split[a][b];[b]scale=270:480,gblur=sigma=6.5,scale=1080:1920,lutrgb=r=max(val-26\\,0):g=max(val-26\\,0):b=max(val-26\\,0),format=gbrp[g];[a][g]blend=all_mode=screen:all_opacity=0.18,unsharp=5:5:0.5,format=yuv420p,noise=alls=4:allf=t[v0]"]
    for i, (y, b, e, ust) in enumerate(A): g += ["-i", y]; f.append(f"[v{i}][{i + 1}:v]overlay=0:{ust}:enable='between(t,{b:.3f},{e:.3f})'[v{i + 1}]")
    if ses: g += ["-i", ses]
    subprocess.run(["ffmpeg", "-y", "-v", "error", *g, "-filter_complex", ";".join(f), "-map", f"[v{len(A)}]", *(["-map", f"{len(A) + 1}:a", "-c:a", "aac", "-b:a", "192k"] if ses else []),
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-t", f"{n / 24:.3f}", "-movflags", "+faststart", c], check=True)
    if ses: print(subprocess.run(["ffmpeg", "-hide_banner", "-i", c, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr.split("volumedetect")[-1].strip()[:80])
    print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,duration", "-of", "csv=p=0", c], capture_output=True, text=True).stdout)
if __name__ == "__main__": main()
