"""Bir sahnenin seslendirmesini (Gemini TTS) ve fon müziğini (Lyria 3 Clip, 30 sn, 0,04 $) üretir; var olanı yeniden üretmez.
  python anime/muzik_uret.py <liste.json> <çıkış klasörü>"""
import base64, json, os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses_provasi import gemini
from okunus import okunus
L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); hata = 0
for ad, m in L.get("soz", {}).items():
    y = f"{K}/{ad}.mp3"
    if not os.path.exists(y): open(y, "wb").write(gemini(okunus(m), dict(L["anlatici"]))); print(ad, "tamam", flush=True)
for ad, m in L.get("muzik", {}).items():
    y = f"{K}/{ad}.mp3"
    if os.path.exists(y): continue
    r = requests.post("https://generativelanguage.googleapis.com/v1beta/models/lyria-3-clip-preview:generateContent", headers={"x-goog-api-key": os.environ["GEMINI_GORSEL_API_KEY"].strip()}, timeout=600, json={"contents": [{"parts": [{"text": m}]}], "generationConfig": {"responseModalities": ["AUDIO", "TEXT"]}})
    v = [q["inlineData"]["data"] for c in (r.json().get("candidates") or []) for q in (c.get("content") or {}).get("parts") or [] if q.get("inlineData")] if r.ok else []
    if v: open(y, "wb").write(base64.b64decode(v[0])); print(ad, "tamam", flush=True)
    else: print(ad, r.status_code, r.text[:600]); hata = 1
sys.exit(hata)
