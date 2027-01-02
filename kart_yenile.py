"""Takvimdeki iki sayfalı kartları güncel soz.py düzeniyle yeniden çizer ve aynı gün/saatte değiştirir. Yarıda kalırsa kaldığı yerden sürer.
  python3 kart_yenile.py <sınır: bu andan (UTC) önce kaydedilmiş gönderiler> <en çok kaç kart> [--liste]"""
import glob, json, os, subprocess, sys, traceback
from datetime import datetime, timedelta, timezone

sinir = datetime.fromisoformat(sys.argv[1].replace("Z", "+00:00")); adet = int(sys.argv[2])
simdi = datetime.now(timezone.utc); isler = []
for f in glob.glob("bolumler/*/bolum.json"):
    b = json.load(open(f, encoding="utf-8")); k = os.path.dirname(f); y = k + "/yayin.jsonl"
    if b.get("tur") == "anime" or not b.get("aciklama") or not os.path.exists(y): continue
    s = [json.loads(x) for x in open(y, encoding="utf-8") if x.strip()]; s = [x for x in s if not x.get("iptal")]
    if not s: continue
    z, kayit = datetime.fromisoformat(s[-1]["zaman"]), datetime.fromisoformat(s[-1]["kayit"])
    if z > simdi + timedelta(hours=3) and kayit < sinir: isler.append((z, os.path.basename(k)))
isler.sort(); print(len(isler), "kart bekliyor")
if "--liste" in sys.argv: print(*[f"{z:%d.%m %H:%M} {a}" for z, a in isler], sep="\n"); raise SystemExit
import paylas, soz
hata = []
for _, ad in isler[:adet]:
    try:
        if soz.akis(f"bolumler/{ad}/bolum.json", False): raise RuntimeError("denetim")
        paylas.degistir(ad); print("TAMAM", ad, flush=True)
    except (Exception, SystemExit) as e:
        traceback.print_exc(); hata.append(ad); print("HATA", ad, e, flush=True)
    finally:
        subprocess.run(["rm", "-rf", f"bolumler/{ad}/uretim"])
        subprocess.run("git add bolumler/*/yayin.jsonl bolumler/*/dagitim.jsonl; git diff --cached --quiet || git commit -qm 'Takvim: kart yeni düzenle değişti [skip ci]'; for i in 1 2 3 4 5; do git pull -q --rebase --autostash && git push -q && break; sleep $((i*3)); done", shell=True)
    if len(hata) >= 2: break                 # iki hata: dur, takvimi bozma
print("hata:", hata); raise SystemExit(bool(hata))
