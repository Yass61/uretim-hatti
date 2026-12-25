"""Anime karelerini üretir. python anime/kare_uret.py <liste.json> <çıkış> [tohum ...]  Ücretsiz FLUX; büyütme yapılmaz."""
import io, json, os, sys, time, urllib.parse, requests
from PIL import Image
L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True)
for g in L:
    for t in map(int, sys.argv[3:] or ["11"]):
        y = f"{K}/{g['ad']}_{t}.jpg"
        if os.path.exists(y): continue
        for d in range(4):
            r = requests.get("https://image.pollinations.ai/prompt/" + urllib.parse.quote(g["istem"][:1800], safe=""), params={"model": g.get("model", "flux"), "width": 1080, "height": 1920, "seed": t, "nologo": "true", "private": "true"}, timeout=240)
            if r.ok and r.headers.get("content-type", "").startswith("image"): im = Image.open(io.BytesIO(r.content)).convert("RGB"); im.save(y, quality=93); print(y, im.size); time.sleep(16); break
            print(g["ad"], r.status_code, r.text[:120]); time.sleep(20 * (d + 1))
