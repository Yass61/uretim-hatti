"""Anime karelerini üretir. python anime/kare_uret.py <liste.json> <çıkış klasörü> [yalnız şu adlar ...]
Listenin ilk karesi üslup ve kişi örneğidir; ötekilere referans verilir (Gemini, 2K, kare başına ~0,05 $)."""
import base64, io, json, os, sys, time, requests
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gorsel import SAGLAYICILAR, anahtar
L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); yalniz = sys.argv[3:]; MODEL = SAGLAYICILAR["gemini"][0]
def ciz(istem, ref, duzen=False):
    p = [{"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(open(r, "rb").read()).decode()}} for r in ref] + [{"text": ("The attached image is the style and character reference of the same film: keep exactly its drawing style, line weight, palette, and the same man's costume. Draw a NEW shot with a different framing: " if ref and not duzen else "") + istem}]
    for d in range(4):
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", params={"key": anahtar("gemini")}, timeout=240, json={"contents": [{"parts": p}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16", "imageSize": "2K"}}})
        if r.ok:
            for q in ((r.json().get("candidates") or [{}])[0].get("content") or {}).get("parts") or []:
                v = q.get("inlineData")
                if v: return Image.open(io.BytesIO(base64.b64decode(v["data"]))).convert("RGB")
        print("yeniden", r.status_code, r.text[:160]); time.sleep(15 * (d + 1))
ana = f"{K}/{L[0]['ad']}.jpg"; n = 0
for i, g in enumerate(L):
    y = f"{K}/{g['ad']}.jpg"
    if (yalniz and g["ad"] not in yalniz) or (not yalniz and os.path.exists(y)): continue
    im = ciz(g["istem"], [f"{K}/{g['duzen']}.jpg"], True) if g.get("duzen") else ciz(g["istem"], [ana] if i and g.get("ref", True) else [])
    if im: im.resize((1296, round(im.height * 1296 / im.width)), Image.LANCZOS).save(y, quality=92); n += 1; print(y, im.size)
print("üretilen", n, "≈", round(n * SAGLAYICILAR["gemini"][1], 2), "$")
