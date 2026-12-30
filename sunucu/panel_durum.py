#!/usr/bin/env python3
"""Zâviye'nin durumunu sunucudaki ortak panele yazar (2 dakikada bir, zaviye-panel.timer). Yapay zekâ ve anahtar kullanmaz.

Kaynak: herkese açık depodaki kayıtlar (yayın takvimi, son ölçüm, konular/panel.json). Depodan yalnız veri okunur, kod çalıştırılmaz.
Bilinmeyen değer yazılmaz. Yazım: aynı klasörde geçici dosya → 0640 → ad değiştirme.
"""
import glob
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Istanbul")
HEDEF = os.environ.get("PANEL_HEDEF", "/var/lib/panel/gelen/zaviye")
YER = os.environ.get("PANEL_YER", "/var/lib/zaviye-panel")
DEPO = "https://github.com/Yass61/uretim-hatti.git"
KANAL = "zaviye"
PLATFORM = {"instagram": "Instagram", "facebook": "Facebook", "tiktok": "TikTok", "youtube": "YouTube"}


def git(*a, sure=100):
    return subprocess.run(["git", *a], check=True, capture_output=True, text=True, timeout=sure).stdout


def guncelle(d: str) -> None:
    """Deponun yalnız gereken klasörlerini, yalnız son hâliyle tutar."""
    if not os.path.isdir(d + "/.git"):
        subprocess.run(["rm", "-rf", d], check=True)
        git("clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", "-b", "main", DEPO, d, sure=300)
        git("-C", d, "sparse-checkout", "set", "--no-cone", "/bolumler/*/*.json", "/bolumler/*/*.jsonl", "/konular/olcum/", "/konular/panel.json")
        git("-C", d, "checkout", "-q", "main", sure=300)
        return
    git("-C", d, "fetch", "-q", "--depth", "1", "origin", "main")
    if git("-C", d, "rev-parse", "HEAD") != git("-C", d, "rev-parse", "FETCH_HEAD"):
        git("-C", d, "reset", "-q", "--hard", "FETCH_HEAD", sure=200)


def oku(yol, yoksa):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except (OSError, ValueError):
        return yoksa


def an(s) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(TZ)


def kis(s, n=90):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"


def yayinlar(d: str) -> list:
    """Takvimdeki geçerli gönderiler: bölüm başına ad, an ve platformlar (iptal ve taslak hariç)."""
    out = []
    for y in sorted(glob.glob(d + "/bolumler/*/bolum.json")):
        b = oku(y, {})
        if b.get("iptal"):
            continue
        k = []
        for n in ("yayin", "dagitim"):
            try:
                satirlar = open(f"{os.path.dirname(y)}/{n}.jsonl", encoding="utf-8").read().splitlines()
            except OSError:
                continue
            for s in satirlar:
                try:
                    r = json.loads(s)
                except ValueError:
                    continue
                if r.get("postproxy") and r.get("zaman") and not r.get("iptal") and not r.get("taslak"):
                    k.append((an(r["zaman"]), r.get("platform", "instagram"), str(r["postproxy"])))
        if k:
            out.append({"id": os.path.basename(os.path.dirname(y)), "ad": kis(b.get("baslik") or os.path.basename(os.path.dirname(y)), 70), "tur": b.get("tur"), "kayit": sorted(k)})
    return sorted(out, key=lambda x: x["kayit"][0][0])


def durum(d: str, simdi: datetime, sorun: list) -> dict:
    elle = oku(d + "/konular/panel.json", {})
    olcum = oku(d + "/konular/olcum/gonderiler.json", {})
    gonderi, alindi = olcum.get("gonderiler") or {}, an(olcum["alindi"]) if olcum.get("alindi") else None
    film, takvim, biten, uyari = [], [], [], list(sorun)
    for y in yayinlar(d):
        ilk = y["kayit"][0][0]
        gelecek = [k for k in y["kayit"] if k[0] > simdi]
        if gelecek:
            pl = ", ".join(dict.fromkeys(PLATFORM.get(p, p) for _, p, _ in gelecek))
            takvim.append({"kanal": KANAL, "ad": y["ad"], "bas": gelecek[0][0].strftime("%Y-%m-%d"), "not": f"{gelecek[0][0]:%H.%M} · {pl}"})
            if y["tur"] != "soz":                                # kısa söz kartları film sayılmaz, yalnız takvimde görünür
                film.append({"id": y["id"], "kanal": KANAL, "ad": y["ad"], "tur": "Dizi bölümü" if y["id"].startswith(("kapi-", "furkan-")) else "Video", "asama": 6, "kisa": "Takvimde", "not": f"Hazır, saat {ilk:%H.%M} yayını bekliyor", "yuzde": 100, "yayin": ilk.strftime("%Y-%m-%d")})
        for z, p, kim in y["kayit"]:
            cikti = (gonderi.get(kim) or {}).get("platform_durum") == "published"
            if cikti and z.date() == simdi.date() and z <= simdi:
                biten.append({"kanal": KANAL, "z": int(z.timestamp()), "ad": kis(f"{y['ad']} yayınlandı ({PLATFORM.get(p, p)})")})
            if not cikti and alindi and z < alindi - timedelta(minutes=15) and z > simdi - timedelta(days=2):
                uyari.append({"duzey": "kirmizi", "ad": "Yayınlanmayan gönderi", "not": kis(f"{y['ad']} · {PLATFORM.get(p, p)}")})
    if alindi and simdi - alindi > timedelta(hours=20):
        uyari.append({"duzey": "sari", "ad": "Yayın ölçümü gecikti", "not": f"Son ölçüm {alindi:%d.%m %H.%M}"})
    out = {"surum": 1, "zaman": int(time.time()), "kanal": [{"id": KANAL, "ad": "Zâviye", "renk": "zv"}]}
    gun = simdi.strftime("%Y-%m-%d")
    al = lambda ad: [x for x in elle.get(ad) or [] if isinstance(x, dict) and x.get("gizle", "9999") > gun]
    temiz = lambda x: {a: b for a, b in x.items() if a != "gizle"}
    out["bekleyen"] = [{"kanal": KANAL, **temiz(x)} for x in al("bekleyen")]
    out["uyari"] = uyari + [temiz(x) for x in al("uyari")]
    var = {f["id"] for f in film}
    out["film"] = [{"kanal": KANAL, **temiz(x)} for x in al("film") if x.get("id") not in var] + film
    out["takvim"] = takvim
    out["biten"] = biten + [{"kanal": KANAL, **temiz(x)} for x in al("biten") if datetime.fromtimestamp(x["z"], TZ).date() == simdi.date()]
    out["abonelik"] = [temiz(x) for x in al("abonelik")]
    # takipçi: son Instagram ölçümü; 7 günlük artış yalnız o güne ait ölçüm varsa
    kay = [(an(r["recorded_at"]), r["stats"]["followers_count"]) for r in _seri(oku(d + "/konular/olcum/profil.json", {})) if (r.get("stats") or {}).get("followers_count") is not None and r.get("recorded_at")]
    if kay:
        kay.sort(); son = kay[-1]; s = {"kanal": KANAL, "abone": son[1]}
        eski = [k for k in kay if timedelta(days=6, hours=12) <= son[0] - k[0] <= timedelta(days=7, hours=12)]
        if eski:
            s["abone7"] = son[1] - min(eski, key=lambda k: abs(son[0] - k[0] - timedelta(days=7)))[1]
        out["sayi"] = [s]
    return {k: v for k, v in out.items() if v != []}


def _seri(x):
    """profil.json içindeki ölçüm kayıtlarını (stats + recorded_at) iç içe nerede olursa olsun bulur."""
    if isinstance(x, dict):
        if "stats" in x and "recorded_at" in x:
            yield x
        for v in x.values():
            yield from _seri(v)
    elif isinstance(x, list):
        for v in x:
            yield from _seri(v)


def yaz(ad: str, veri: dict) -> None:
    gecici = f"{HEDEF}/.{ad}.{os.getpid()}.gecici"
    try:
        with open(gecici, "w", encoding="utf-8") as f:
            json.dump(veri, f, ensure_ascii=False, indent=1); f.flush(); os.fsync(f.fileno())
        os.chmod(gecici, 0o640)
        os.replace(gecici, f"{HEDEF}/{ad}")
    finally:
        if os.path.exists(gecici):
            os.remove(gecici)


def main() -> None:
    d, damga, sorun = YER + "/depo", YER + "/son-basari", []
    try:
        guncelle(d); open(damga, "w").write(str(time.time()))
    except (subprocess.SubprocessError, OSError) as h:
        print("depo alınamadı:", type(h).__name__, (getattr(h, "stderr", "") or "")[-300:], file=sys.stderr)
        son = os.path.getmtime(damga) if os.path.exists(damga) else 0
        if not son: raise SystemExit(1)                          # hiç veri yokken boş durum yazılmaz
        if time.time() - son > 1800: sorun.append({"duzey": "sari", "ad": "Kayıtlar güncellenemiyor", "not": f"Son güncelleme {datetime.fromtimestamp(son, TZ):%d.%m %H.%M}"})
    if os.environ.get("PANEL_BOT", "1") == "1":
        r = subprocess.run(["systemctl", "is-active", "zaviye-bot"], capture_output=True, text=True).stdout.strip()
        if r in ("failed", "inactive"): sorun.append({"duzey": "kirmizi", "ad": "Telegram botu çalışmıyor", "not": "Zâviye onay botu durmuş"})
    v = durum(d, datetime.now(TZ), sorun); yaz("durum.json", v)
    print("yazıldı:", ", ".join(f"{k} {len(x)}" for k, x in v.items() if isinstance(x, list)))


if __name__ == "__main__":
    main()
