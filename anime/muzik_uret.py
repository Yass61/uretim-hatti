"""Bir sahnenin seslendirmesini (Gemini TTS) ve fon müziğini (Lyria 3 Clip, 30 sn, 0,04 $) üretir; var olanı yeniden üretmez.
  python anime/muzik_uret.py <liste.json> <çıkış klasörü>"""
import base64, json, os, sys, requests
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ses_provasi import gemini
from okunus import okunus
def dinle(y):
    """Müziği bir de modele dinletir: söz, isim, melodi çalgısı var mı (kulakla denetim yok)."""
    r = requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent", headers={"x-goog-api-key": os.environ["GEMINI_GORSEL_API_KEY"].strip()}, timeout=180, json={"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(y, "rb").read()).decode()}}, {"text": "Listen carefully. In 6 short lines: 1) instruments heard, 2) any human voice, breath, humming? any recognisable WORDS or names (write them), 3) tempo BPM and time feel, 4) how it develops (seconds), 5) does it feel like a Sufi dhikr circle or like a film trailer / something else, 6) any flaw, noise or abrupt change."}]}]})
    print(y, r.json()["candidates"][0]["content"]["parts"][0]["text"] if r.ok else r.text[:200], flush=True)
L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); hata = 0
for ad, m in L.get("soz", {}).items():
    y = f"{K}/{ad}.mp3"
    if not os.path.exists(y): open(y, "wb").write(gemini(okunus(m if isinstance(m, str) else m["metin"]), {**L["anlatici"], **({} if isinstance(m, str) else {k: m[k] for k in ("ses", "stil", "model") if k in m})}))   # cümleye özel okuma talimatı verilebilir; print(ad, "tamam", flush=True)
for ad, (sure, ayet) in L.get("tilavet", {}).items():      # hep aynı okuyucu (ayar.json), âyet bütün
    from tilavet import indir
    y = f"{K}/{ad}.mp3"
    if not os.path.exists(y): indir(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ayar.json"), encoding="utf-8")).get("tilavet", {}).get("okuyucu", "Ghamadi_40kbps"), sure, ayet, y); print(ad, "tamam", flush=True)
for ad, m in L.get("muzik", {}).items():
    y = f"{K}/{ad}.mp3"
    if os.path.exists(y): continue
    r = requests.post("https://generativelanguage.googleapis.com/v1beta/models/lyria-3-clip-preview:generateContent", headers={"x-goog-api-key": os.environ["GEMINI_GORSEL_API_KEY"].strip()}, timeout=600, json={"contents": [{"parts": [{"text": m}]}], "generationConfig": {"responseModalities": ["AUDIO", "TEXT"]}})
    v = [q["inlineData"]["data"] for c in (r.json().get("candidates") or []) for q in (c.get("content") or {}).get("parts") or [] if q.get("inlineData")] if r.ok else []
    if v: open(y, "wb").write(base64.b64decode(v[0])); print(ad, "tamam", flush=True); dinle(y)
    else: print(ad, r.status_code, r.text[:600]); hata = 1
sys.exit(hata)
