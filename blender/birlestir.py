"""Kareleri birleştirir ve denetler. python blender/birlestir.py <kare klasörü> <beklenen> <çıktı.mp4>"""
import glob, subprocess, sys
import numpy as np
from PIL import Image
k, n, c = sys.argv[1], int(sys.argv[2]), sys.argv[3]
d = sorted(glob.glob(k + "/*.png")); assert len(d) == n, f"eksik kare: {len(d)}/{n}"
L = [np.asarray(Image.open(x).convert("L").resize((90, 160)), float) for x in d]
siyah = [i for i, x in enumerate(L) if x.mean() < 12]; patlak = [i for i, x in enumerate(L) if (x > 250).mean() > .05]
print("ortalama parlaklık", round(np.mean([x.mean() for x in L]), 1), "| siyah", siyah[:5], "| patlak", patlak[:5])
assert not siyah and not patlak, "kare denetimi kaldı"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "24", "-pattern_type", "glob", "-i", k + "/*.png", "-vf",
  "scale=1080:1920:flags=lanczos,split[a][b];[b]gblur=sigma=26,eq=brightness=-0.10[g];[a][g]blend=all_mode=screen:all_opacity=0.22,noise=alls=5:allf=t,format=yuv420p",
  "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-movflags", "+faststart", c], check=True)
