"""Seçilmiş kareleri video modeliyle canlandırır (yalnız kodla olmayan hareket: yürüyüş, dönüş).
python anime/video_uret.py <liste.json> <kare klasörü> <çıkış klasörü> [adlar]   Tavan: TAVAN_USD (varsayılan 1,5)."""
import base64, json, os, sys, time, requests
UC = {"omni": ("gemini-omni-1.2-flash", .07), "wan": ("alibaba/wan-3.0/image-to-video", .05), "kling": ("fal-ai/kling-video/v3/pro/image-to-video", .14)}
L = json.load(open(sys.argv[1], encoding="utf-8")); K, C = sys.argv[2:4]; yalniz = sys.argv[4:]; os.makedirs(C, exist_ok=True)
B = {"Authorization": "Key " + os.environ.get("FAL_KEY", "").strip(), "Content-Type": "application/json"}
L = [g for g in L if (not yalniz and not os.path.exists(f"{C}/{g['ad']}.mp4")) or g["ad"] in yalniz]
tut = sum(UC[g.get("model", "omni")][1] * g.get("sure", 5) for g in L); print("tahmin", round(tut, 2), "$")
if tut > float(os.environ.get("TAVAN_USD", "1.5")): sys.exit("tavan aşılıyor")
hata = 0
for g in L:
    m = g.get("model", "omni"); s = g.get("sure", 5); uri = "data:image/jpeg;base64," + base64.b64encode(open(f"{K}/{g['kare']}.jpg", "rb").read()).decode()
    if m == "omni":   # çizimlerle aynı Gemini hesabı; FAL_KEY bu depoda geçersiz (25.12.2026)
        t = time.time(); r = requests.post("https://generativelanguage.googleapis.com/v1beta/interactions", headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"].strip()}, timeout=900, json={"model": UC[m][0],
            "input": [{"type": "image", "data": uri.split(",", 1)[1], "mime_type": "image/jpeg"}, {"type": "text", "text": "<FIRST_FRAME> " + g["istem"] + " Single continuous shot. No dialogue, no music."}],
            "generation_config": {"video_config": {"task": "image_to_video"}}, "response_format": {"type": "video", "aspect_ratio": g.get("oran", "9:16"), "resolution": "720p", "duration": f"{s}s"}})
        j = r.json() if r.ok else {}; vd = [c for a in j.get("steps", []) if a.get("type") == "model_output" for c in a.get("content", []) if c.get("type") == "video" and c.get("data")]
        if not vd: print(g["ad"], r.status_code, r.text[:500]); hata = 1
        if not vd and r.status_code == 402: sys.exit("Gemini bakiyesi bitti")
        if not vd: continue
        open(f"{C}/{g['ad']}.mp4", "wb").write(base64.b64decode(vd[0]["data"])); print(g["ad"], m, "tamam", round(time.time() - t), "sn"); continue
    v = {"start_image_url": uri, "prompt": g["istem"]}
    v.update({"duration": s, "resolution": g.get("cozunurluk", "720p"), "aspect_ratio": g.get("oran", "9:16"), "audio": False, "enable_prompt_expansion": False} if m == "wan" else {"duration": str(s), "generate_audio": False, "cfg_scale": .5})
    r = requests.post(f"https://queue.fal.run/{UC[m][0]}", headers=B, json=v, timeout=120)
    if not r.ok: print(g["ad"], r.status_code, r.text[:300]); hata = 1; continue
    d = r.json(); t = time.time()
    while time.time() - t < 1200:
        q = requests.get(d["status_url"], headers=B, timeout=60).json()
        if q.get("status") == "COMPLETED": break
        time.sleep(8)
    x = requests.get(d["response_url"], headers=B, timeout=60); j = x.json()
    if not (j.get("video") or {}).get("url"): print(g["ad"], x.status_code, str(j)[:300]); hata = 1; continue
    open(f"{C}/{g['ad']}.mp4", "wb").write(requests.get(j["video"]["url"], timeout=300).content); print(g["ad"], m, "tamam", round(time.time() - t), "sn")
sys.exit(hata)
