"""Seçilmiş kareleri video modeliyle canlandırır (yalnız kodla olmayan hareket: yürüyüş, dönüş).
python anime/video_uret.py <liste.json> <kare klasörü> <çıkış klasörü> [adlar]   Tavan: TAVAN_USD (varsayılan 1,5)."""
import base64, json, os, sys, time, requests
UC = {"wan": ("alibaba/wan-3.0/image-to-video", .05), "kling": ("fal-ai/kling-video/v3/pro/image-to-video", .14)}
L = json.load(open(sys.argv[1], encoding="utf-8")); K, C = sys.argv[2:4]; yalniz = sys.argv[4:]; os.makedirs(C, exist_ok=True)
B = {"Authorization": "Key " + os.environ["FAL_KEY"].strip(), "Content-Type": "application/json"}
L = [g for g in L if (not yalniz and not os.path.exists(f"{C}/{g['ad']}.mp4")) or g["ad"] in yalniz]
tut = sum(UC[g.get("model", "wan")][1] * g.get("sure", 5) for g in L); print("tahmin", round(tut, 2), "$")
if tut > float(os.environ.get("TAVAN_USD", "1.5")): sys.exit("tavan aşılıyor")
hata = 0
for g in L:
    m = g.get("model", "wan"); s = g.get("sure", 5); uri = "data:image/jpeg;base64," + base64.b64encode(open(f"{K}/{g['kare']}.jpg", "rb").read()).decode()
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
