"""Haftalık üretim: kuyruktan senaryosu yazılmış ilk N bölümü üretime gönderir.

  python3 haftalik.py            -> uret.yml'yi her bölüm için başlatır, sira.json'u günceller
  python3 haftalik.py --deneme   -> yalnız ne yapacağını yazar

Senaryo yazımı burada yapılmaz (her çalışmada yapay zekâ harcaması olmasın diye); senaryolar
toplu yazılıp bolumler/<ad>/bolum.json olarak eklenir ve kuyrukta "yazildi" durumuna geçer.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone

KOK = os.path.dirname(os.path.abspath(__file__))
SIRA = os.path.join(KOK, "konular", "sira.json")


def plan(sira: dict, adet: int, ay_ust: int) -> tuple[list[str], int]:
    ay = datetime.now(timezone.utc).strftime("%Y-%m")
    bu_ay = sum(1 for k in sira["konular"] if (k.get("uretim") or "").startswith(ay))
    hazir = [k["slug"] for k in sira["konular"] if k["durum"] == "yazildi"
             and os.path.exists(os.path.join(KOK, "bolumler", k["slug"], "bolum.json"))]
    return hazir[:max(0, min(adet, ay_ust - bu_ay))], len(hazir)


def main():
    ayar = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8")).get("haftalik") or {}
    adet, ay_ust = ayar.get("adet", 3), ayar.get("aylik_ust", 14)
    sira = json.load(open(SIRA, encoding="utf-8"))
    secilen, hazir = plan(sira, adet, ay_ust)
    print("seçilen:", secilen, "| hazır senaryo:", hazir)
    if "--deneme" in sys.argv:
        return
    import requests
    import telegram

    b = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}
    depo = os.environ.get("GITHUB_REPOSITORY", "Yass61/uretim-hatti")
    for ad in secilen:
        r = requests.post(f"https://api.github.com/repos/{depo}/actions/workflows/uret.yml/dispatches", headers=b,
                          json={"ref": "main", "inputs": {"bolum": ad, "asama": "uret", "gonder": "true"}}, timeout=30)
        if r.status_code != 204:
            telegram.mesaj(f"Zâviye: {ad} üretimi başlatılamadı ({r.status_code}).")
            continue
        for k in sira["konular"]:
            if k["slug"] == ad:
                k["durum"], k["uretim"] = "uretiliyor", datetime.now(timezone.utc).isoformat(timespec="seconds")
    json.dump(sira, open(SIRA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kalan = hazir - len(secilen)
    if not secilen:
        telegram.mesaj("Zâviye: bu hafta üretilecek hazır senaryo yok. Kuyruğa senaryo eklenmeli.")
    elif kalan < adet:
        telegram.mesaj(f"Zâviye: {len(secilen)} bölüm üretime girdi. Kuyrukta {kalan} hazır senaryo kaldı; "
                       "gelecek hafta için senaryo eklenmeli.")


if __name__ == "__main__":
    main()
