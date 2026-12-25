"""Kareleri birleştirir, altyazı ve sesi ekler, denetler. python blender/birlestir.py <kare klasörü> <çıktı.mp4> <film.json> [ses.wav]"""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from PIL import Image, ImageDraw
def altyazilar(F, K):
    """Her söz için öbekler: konuşanın adı (altın) + en çok iki satır. → [(png, bas, bit)]"""
    from kurgu import ALTIN, F_ORTA, _golgeli, altyazi_klasik, parcala_klasik, yazi
    o = []
    for i, s in enumerate(F.get("konusma", [])):
        p = parcala_klasik(s["metin"], 46); top = sum(map(len, p)); t = s["bas"]
        for j, m in enumerate(p):
            b = t + (s["bit"] - s["bas"]) * len(m) / top; im = Image.new("RGBA", (1080, 340), (0, 0, 0, 0)); im.alpha_composite(altyazi_klasik(m), (0, 70))
            if s["ad"]: a = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(a).text((540, 45), s["ad"], font=yazi(F_ORTA, 38), fill=ALTIN, anchor="mm"); im = Image.alpha_composite(im, _golgeli(a))
            y = f"{K}/alt{i}_{j}.png"; im.save(y); o.append((y, max(0, t - .05), b + (.25 if j == len(p) - 1 else 0))); t = b
    return o
def main():
    k, c, F = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8")); ses = sys.argv[4] if len(sys.argv) > 4 else None; n = round(sum(x["sure"] for x in F["cekimler"]) * 24)
    d = sorted(glob.glob(k + "/*.png")); assert len(d) == n, f"eksik kare: {len(d)}/{n}"
    L = [np.asarray(Image.open(x).convert("L").resize((90, 160)), float) for x in d]
    siyah = [i for i, x in enumerate(L) if x.mean() < 12]; patlak = [i for i, x in enumerate(L) if (x > 250).mean() > .05]
    print("ortalama parlaklık", round(np.mean([x.mean() for x in L]), 1), "| siyah", siyah[:5], "| patlak", patlak[:5]); assert not siyah and not patlak, "kare denetimi kaldı"
    A = altyazilar(F, os.path.dirname(os.path.abspath(c))); g = ["-framerate", "24", "-pattern_type", "glob", "-i", k + "/*.png"]
    f = ["[0:v]scale=1080:1920:flags=lanczos,format=gbrp,split[a][b];[b]scale=270:480,gblur=sigma=6.5,scale=1080:1920,lutrgb=r=max(val-26\\,0):g=max(val-26\\,0):b=max(val-26\\,0),format=gbrp[g];[a][g]blend=all_mode=screen:all_opacity=0.18,unsharp=5:5:0.5,format=yuv420p,noise=alls=4:allf=t[v0]"]
    for i, (y, b, e) in enumerate(A): g += ["-i", y]; f.append(f"[v{i}][{i + 1}:v]overlay=0:1330:enable='between(t,{b:.3f},{e:.3f})'[v{i + 1}]")
    if ses: g += ["-i", ses]
    subprocess.run(["ffmpeg", "-y", "-v", "error", *g, "-filter_complex", ";".join(f), "-map", f"[v{len(A)}]", *(["-map", f"{len(A) + 1}:a", "-c:a", "aac", "-b:a", "192k"] if ses else []),
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-t", f"{n / 24:.3f}", "-movflags", "+faststart", c], check=True)
    if ses: print(subprocess.run(["ffmpeg", "-hide_banner", "-i", c, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr.split("volumedetect")[-1].strip()[:80])
    print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,duration", "-of", "csv=p=0", c], capture_output=True, text=True).stdout)
if __name__ == "__main__": main()
