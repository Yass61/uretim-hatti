"""Sessiz animasyona altyazı ve ses ekler. python anime/bitir.py <sessiz.mp4> <film.json> <ses.wav> <çıktı.mp4>"""
import json, os, subprocess, sys
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "blender")]
from PIL import Image, ImageFilter
from birlestir import altyazilar
s, fy, w, c = sys.argv[1:5]; F = json.load(open(fy, encoding="utf-8")); A = altyazilar(F, os.path.dirname(os.path.abspath(c))); g = ["-i", s]; f = ["[0:v]noise=alls=3:allf=t[v0]"]; sure = sum(x["sure"] for x in F["cekimler"])
for y, *_ in A:                                                   # parlak zeminde okunsun: yazının arkasına yumuşak karartı
    im = Image.open(y); a = im.getchannel("A").filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(215, int(v * 1.15))); z = Image.new("RGBA", im.size, (6, 8, 18, 0)); z.putalpha(a); Image.alpha_composite(z, im).save(y)
for i, (y, b, e, u) in enumerate(A): g += ["-i", y]; f.append(f"[v{i}][{i + 1}:v]overlay=0:{u}:enable='between(t,{b:.3f},{e:.3f})'[v{i + 1}]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *g, "-i", w, "-filter_complex", ";".join(f), "-map", f"[v{len(A)}]", "-map", f"{len(A) + 1}:a", "-c:v", "libx264", *(["-crf", "22", "-maxrate", "4M", "-bufsize", "8M"] if len(sys.argv) > 5 else ["-crf", "19"]), "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{sure:.3f}", "-movflags", "+faststart", c], check=True)
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,duration", "-of", "csv=p=0", c], capture_output=True, text=True).stdout)
print([q for q in subprocess.run(["ffmpeg", "-hide_banner", "-i", c, "-vf", "blackdetect=d=0.05:pix_th=0.03", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines() if "_volume" in q or "black_start" in q])
