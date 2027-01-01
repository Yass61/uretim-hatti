"""Her akşam son 7 günün en çok gönderilen/kaydedilen kartını Instagram hikâyesine koyar (Yasin, 01.01.2027: «Hikayeye koymaya başla»).

  python3 hikaye.py [--deneme] [--zaman 2027-01-01T20:45]   Kayıt: konular/hikaye.jsonl. Günde bir; aynı kart ikinci kez konmaz.
Seçim konular/olcum/gonderiler.json'dan: erişimi 1.000'i geçenlerde (gönderme + kaydetme) / erişim; yoksa erişimi en yüksek kart.
Video üretim çıktısından (GitHub artifact) iner. Hikâyede yazı ve bağlantı çıkartması API'den konamaz.
"""
from __future__ import annotations

import argparse, json, os, re, subprocess, tempfile
from datetime import datetime, timedelta, timezone

from paylas import API, KOK

TR = timezone(timedelta(hours=3)); SAAT = "20:45"; EN_UZUN_SN = 59.0          # uzun video hikâyede bölünür, tilavet kesilir
KAYIT = os.path.join(KOK, "konular", "hikaye.jsonl")


def kayitlar(yol: str = KAYIT) -> list[dict]:
    return [json.loads(s) for s in open(yol, encoding="utf-8") if s.strip()] if os.path.exists(yol) else []


def adaylar(gonderi: dict, konmus: set[str], simdi: datetime, gun: int = 7) -> list[str]:
    """En iyiden başlayarak bölüm adları."""
    r = []
    for g in gonderi.values():
        h = g.get("ham") or {}; e = h.get("reach") or 0
        if g.get("platform") != "instagram" or g.get("platform_durum") != "published" or not g.get("bolum") or not e or g["bolum"] in konmus:
            continue
        if not timedelta(0) <= simdi - datetime.fromisoformat(g["zaman"].replace("Z", "+00:00")) <= timedelta(days=gun):
            continue
        r.append((e >= 1000, ((h.get("shares") or 0) + (h.get("saved") or 0)) / e if e >= 1000 else e, g["bolum"]))
    return [b for *_, b in sorted(r, reverse=True)]


def video_indir(ad: str, klasor: str) -> str | None:
    if not re.fullmatch(r"[a-z0-9-]{1,60}", ad):
        return None
    depo = os.environ["GITHUB_REPOSITORY"]
    c = subprocess.run(["gh", "api", f"repos/{depo}/actions/artifacts?per_page=100", "--paginate", "--jq",
                        f'.artifacts[]|select(.name|test("^{ad}-[0-9]+$"))|select(.expired|not)|[.created_at,.name]|@tsv'], capture_output=True, text=True, check=True).stdout.split("\n")
    c = sorted(x for x in c if x)
    if not c:
        return None
    h = os.path.join(klasor, ad)
    subprocess.run(["gh", "run", "download", "-R", depo, "-n", c[-1].split("\t")[1], "-D", h], check=True)
    v = [os.path.join(k, f) for k, _, d in os.walk(h) for f in d if f == "video.mp4"]
    return v[0] if v else None


def koy(deneme: bool = False, zaman: str | None = None) -> str:
    import requests
    from dagit import sure

    simdi = datetime.now(timezone.utc); gun = simdi.astimezone(TR).strftime("%Y-%m-%d"); K = [k for k in kayitlar() if not k.get("iptal")]
    z = datetime.fromisoformat(zaman or f"{gun}T{SAAT}").replace(tzinfo=TR)
    if any(k["zaman"][:10] == z.strftime("%Y-%m-%d") for k in K):
        return "hikâye: bugünkü zaten var"
    if z < simdi + timedelta(minutes=10):
        return "hikâye: bugünün saati geçti"
    gonderi = json.load(open(os.path.join(KOK, "konular", "olcum", "gonderiler.json"), encoding="utf-8"))["gonderiler"]
    hesap = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))["yayin"]["profiller"][0]
    with tempfile.TemporaryDirectory() as t:
        for ad in adaylar(gonderi, {k["bolum"] for k in K}, simdi):
            v = video_indir(ad, t)
            if not v or sure(v) > EN_UZUN_SN:
                print("hikâye: atlandı (video yok ya da uzun):", ad); continue
            a = [("profiles[]", hesap), ("post[body]", ""), ("post[scheduled_at]", z.isoformat()), ("platforms[instagram][format]", "story"), ("platforms[instagram][made_with_ai]", "true")]
            if deneme:
                return f"hikâye DENEME: {ad} {a}"
            with open(v, "rb") as f:
                r = requests.post(f"{API}/posts", headers={"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"}, data=a, files=[("media[]", ("video.mp4", f, "video/mp4"))], timeout=900)
            if r.status_code >= 400:
                raise SystemExit(f"hikâye {ad}: Postproxy {r.status_code}: {r.text[:400]}")
            j = r.json()
            with open(KAYIT, "a", encoding="utf-8") as f:
                f.write(json.dumps({"bolum": ad, "postproxy": j.get("id"), "zaman": z.isoformat(), "kayit": simdi.isoformat(timespec="seconds")}, ensure_ascii=False) + "\n")
            return f"hikâye takvimde: {ad} {z:%d.%m %H:%M} · {j.get('id')} · {j.get('status')} · {j.get('scheduled_at')} · {json.dumps(j.get('platforms'), ensure_ascii=False)[:500]}"
    return "hikâye: uygun kart yok"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--deneme", action="store_true"); ap.add_argument("--zaman"); g = ap.parse_args()
    print(koy(g.deneme, g.zaman))
