"""Anime karelerini üretir. python anime/kare_uret.py <liste.json> <çıkış klasörü> [yalnız şu adlar ...]
Listenin ilk karesi üslup ve kişi örneğidir; ötekilere referans verilir (Gemini, 2K, kare başına ~0,05 $)."""
import base64, io, json, os, sys, time, requests
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gorsel import SAGLAYICILAR, anahtar
L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); yalniz = sys.argv[3:]; MODEL = SAGLAYICILAR["gemini"][0]
def ciz(istem, ref, duzen=False, oran="9:16", boyut="2K"):
    p = [{"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(open(r, "rb").read()).decode()}} for r in ref] + [{"text": ("The attached image is the style and character reference of the same film: keep exactly its drawing style, line weight, palette, and the same man's costume. Draw a NEW shot with a different framing: " if ref and not duzen else "") + istem}]
    for d in range(4):
        r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", params={"key": anahtar("gemini")}, timeout=240, json={"contents": [{"parts": p}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": oran, "imageSize": boyut}}})
        if r.ok:
            for q in ((r.json().get("candidates") or [{}])[0].get("content") or {}).get("parts") or []:
                v = q.get("inlineData")
                if v: return Image.open(io.BytesIO(base64.b64decode(v["data"]))).convert("RGB")
        if r.status_code in (400, 401, 402, 403): sys.exit(f"DUR {r.status_code}: {r.json().get('error', {}).get('message', r.text)[:300]}")   # 402 = Gemini bakiyesi bitti; beklemek boşuna
        print("yeniden", r.status_code, r.text[:160]); time.sleep(15 * (d + 1))
if not yalniz and len(L) > 5 and not os.path.exists(f"{K}/{L[0]['ad']}.jpg"): sys.exit("DUR: eski kareler yok; hepsini baştan çizmek para yakar")
ad_ = [g['ad'] for g in L]; cift = sorted({a for a in ad_ if ad_.count(a) > 1})
if cift: sys.exit(f"DUR: aynı kare adı iki kez: {cift}")   # 27.12.2026: çakışan adlar sessizce atlandı, eski kare kullanıldı
ana = f"{K}/{L[0]['ad']}.jpg"; n = 0
for i, g in enumerate(L):
    y = f"{K}/{g['ad']}.jpg"
    if (yalniz and g["ad"] not in yalniz) or (not yalniz and os.path.exists(y)): continue
    if g.get("levha"):  # poz levhası: aynı kişinin 4 ardışık pozu tek görselde (2x2), yeşil zemin, tam boy saklanır
        im = ciz(g["istem"], [f"{K}/{r}.jpg" for r in g["levha"]], True, g.get("oran", "9:16"), g.get("boyut", "2K"))  # 4K görsel 0,113 $, 2K 0,050 $
        if im: im.save(y, quality=93); n += 1; print(y, im.size)
        continue
    im = ciz(g["istem"], [f"{K}/{g['duzen']}.jpg"], True, g.get("oran", "9:16")) if g.get("duzen") else ciz(g["istem"], [ana] if i and g.get("ref", True) else [])
    if im: G_ = 1296 if im.height >= im.width else im.width; im.resize((G_, round(im.height * G_ / im.width)), Image.LANCZOS).save(y, quality=92); n += 1; print(y, im.size)
print("üretilen", n, "≈", round(n * SAGLAYICILAR["gemini"][1], 2), "$")
