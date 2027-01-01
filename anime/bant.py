"""Bant: bir filmin eksik parçalarını bulur ve getirir. Durum defteri yoktur; durum = anime-kare dalında dosyanın olup olmaması (tek kaynak).
  python3 anime/bant.py plan <f03>              → GITHUB_OUTPUT: kare=[...], klip=[...], ses=true|false
  python3 anime/bant.py getir <f03> <hedef>     → yalnız bu filmin dosyaları (dalın tamamı 1,1 GB)
Bölüm tarifi (anime/tarif/f03.py): SES_LISTE (anime/<ad>.json), KARE_LISTE, KLIP = {klip: (kare.jpg, istem, sn)}; klip yoksa karesi kodla canlanır, film durmaz."""
import importlib, json, os, subprocess, sys, urllib.parse, requests
KOK = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, KOK + "/tarif")
HAM = f"https://raw.githubusercontent.com/{os.environ.get('GITHUB_REPOSITORY', 'Yass61/uretim-hatti')}/"
V, R = "video/omer-video/", "kare/omer-kare/"
def dal(): return set(subprocess.run(["git", "ls-tree", "-r", "--full-tree", "--name-only", "origin/anime-kare"], capture_output=True, text=True, check=True, cwd=KOK).stdout.split("\n"))
def sesler(M):
    L = json.load(open(f"{KOK}/{M.SES_LISTE}-ses.json", encoding="utf-8")); k = f"ses/{M.SES_LISTE}/"
    return [k + a + ".mp3" for a in [v for p in L["paragraf"].values() for v in p] + list(L.get("tilavet", {}))] + [k + "zaman.json"]
def plan(M, D):
    KL = getattr(M, "KLIP", {}); y = {p["y"] for p in M.P if p.get("y")}; klip = [k for k in KL if k in y and V + k + ".mp4" not in D]
    gerek = {q for q in y if q.endswith(".jpg")} | {KL[k][0] for k in KL if k in y}; kare = sorted(q[:-4] for q in gerek if R + q not in D)
    return dict(kare=kare, klip=klip, ses=any(s not in D for s in sesler(M)))
def getir(M, D, h):
    KL = getattr(M, "KLIP", {}); y = {p["y"] for p in M.P if p.get("y")}; L = sesler(M) + [R + q for q in y if q.endswith(".jpg")]; e = []
    for q in y - {q for q in y if q.endswith(".jpg")}: L += [V + q + ".mp4"] if V + q + ".mp4" in D else [R + KL[q][0]] if q in KL else ["taslak:" + q + ".mp4"]   # taslak: 3B harita
    for q in L:
        b, c = ("taslak/", q[7:]) if q.startswith("taslak:") else ("anime-kare/", q); o = f"{h}/{V + c if b[0] == 't' else c}"; os.makedirs(os.path.dirname(o), exist_ok=True)
        r = next((r for r in (requests.get(HAM + b + urllib.parse.quote(c), timeout=120) for _ in range(3)) if r.ok), None)
        if r is None: e.append(q); continue
        open(o, "wb").write(r.content)
    if e: sys.exit(f"DUR, eksik: {e}")
    print("getirildi", len(L))
if __name__ == "__main__":
    M = importlib.import_module(sys.argv[2]); D = dal()
    if len(D) < 500 or not any(q.startswith(R) for q in D): sys.exit("DUR: dal okunamadı; var olan kareler yeniden çizilirdi")   # 01.01.2027: göreli yol boş liste verdi
    if sys.argv[1] == "getir": getir(M, D, sys.argv[3]); sys.exit()
    s = plan(M, D); t = "".join(f"{k}={json.dumps(v)}\n" for k, v in s.items()); print(t)
    if os.environ.get("GITHUB_OUTPUT"): open(os.environ["GITHUB_OUTPUT"], "a").write(t)
