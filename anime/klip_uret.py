"""Bir kareyi klibe çevirir (Replicate, MiniMax H3-Lite, 768P; ~0,04 $/sn). python3 anime/klip_uret.py <f03> <klip adı> <çıkış klasörü>
REPLICATE_API_TOKEN yoksa ya da iki deneme boşa çıkarsa çıkış 0'dır ve dosya yazılmaz: kurgu kareyi kodla canlandırır, film durmaz."""
import importlib, os, sys, time, requests
K0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K0 + "/tarif"); from bant import HAM, R
M = importlib.import_module(sys.argv[1]); ad, k = sys.argv[2:4]; kare, istem, sn = M.KLIP[ad]; t = os.environ.get("REPLICATE_API_TOKEN", "").strip(); os.makedirs(k, exist_ok=True)
if not t: print("anahtar yok; klip atlandı", ad); sys.exit()
H = {"Authorization": f"Bearer {t}"}
for d in range(2):
    r = requests.post("https://api.replicate.com/v1/models/minimax/h3-lite/predictions", headers=H, timeout=120, json={"input": dict(prompt=istem, first_frame_image=HAM + "anime-kare/" + R + kare, duration=sn, resolution="768P")})
    if r.status_code in (401, 402, 403): print("DUR", r.status_code, r.json().get("detail", "")[:200]); sys.exit()
    c = r.json() if r.ok else {}; son = time.time() + 900
    while c.get("status") in ("starting", "processing") and time.time() < son: time.sleep(8); c = requests.get(c["urls"]["get"], headers=H, timeout=60).json()
    if c.get("status") == "succeeded":
        o = c["output"]; open(f"{k}/{ad}.mp4", "wb").write(requests.get(o[0] if isinstance(o, list) else o, timeout=300).content); print("klip", ad, sn, "sn", c.get("metrics")); sys.exit()
    print("olmadı", ad, r.status_code, str(c.get("error") or r.text)[:200], flush=True); time.sleep(20)
