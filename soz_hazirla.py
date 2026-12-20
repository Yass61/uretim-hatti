"""konular/soz-kartlari.json'dan sıradaki söz kartı bölümlerini açar.

python3 soz_hazirla.py 3   → kullanılmamış en yüksek puanlı 3 söz (aynı kişi art arda gelmez)
Arka plan ve ezgi kütüphanede sırayla döner. Kullanılan sözler bolumler/soz-NNN klasörlerinden anlaşılır.
"""
from __future__ import annotations

import glob
import json
import os
import sys

KAYNAK = "konular/soz-kartlari.json"


def kullanilan() -> set[int]:
    return {json.load(open(p, encoding="utf-8")).get("soz_no") for p in glob.glob("bolumler/soz-*/bolum.json")}


def bos_saat(z: str) -> str:
    """Aynı dakikada başka paylaşım varsa 30 dk ileri kaydırır (takvim çakışmasın)."""
    from datetime import datetime, timedelta
    dolu = set()
    for y in glob.glob("bolumler/*/yayin.jsonl"):
        for satir in open(y, encoding="utf-8"):
            try:
                dolu.add(json.loads(satir).get("zaman", "")[:16])
            except ValueError:
                pass
    t = datetime.fromisoformat(z)
    while t.isoformat()[:16] in dolu:
        t += timedelta(minutes=30)
    return t.isoformat()


def hazirla(adet: int, saatler: list[str] | None = None) -> list[str]:
    sozler = json.load(open(KAYNAK, encoding="utf-8"))
    eski = kullanilan()
    sira = sorted([s for s in sozler if s["no"] not in eski and (not s.get("yeni") or s.get("denetlendi")) and not s.get("cikar")], key=lambda s: (s.get("sira", 999), -s["puan"], s["no"]))
    arka = sorted(glob.glob("varliklar/arkaplan/*.jpg"))
    ezgi = sorted(glob.glob("varliklar/ezgi/*.mp3"))
    sayac = len(glob.glob("bolumler/soz-*"))
    secilen, onceki = [], None
    for s in sira:
        if len(secilen) == adet:
            break
        if s["soyleyen"] == onceki:
            continue
        secilen.append(s)
        onceki = s["soyleyen"]
    yollar = []
    for s in secilen:
        sayac += 1
        ad = f"soz-{sayac:03d}"
        b = {"tur": "soz", "soz_no": s["no"], "baslik": f"{s['soyleyen']}: {s['konu']}",
             "soyleyen": s["soyleyen"], "soz": s["soz"], "tefekkur": s.get("tefekkur", ""),
             "kaynak": s["kaynak"], "kaynak_ekran": s.get("kaynak_ekran") or s["kaynak"], "arapca": s.get("arapca", ""),
             "arkaplan": arka[(sayac - 1) % len(arka)], "ezgi": ezgi[(sayac - 1) % len(ezgi)],
             "paylasim_metni": f"“{s['soz']}”\n— {s['soyleyen']}\n\n{s.get('tefekkur', '')}\n\nKaynak: {s.get('kaynak_ekran') or s['kaynak']}",
             "etiketler": ["tasavvuf", "hikmet", "zaviye", s["konu"].replace(" ", "").replace("â", "a")]}
        if saatler:
            b["yayin_zamani"] = bos_saat(saatler[len(yollar) % len(saatler)])
        os.makedirs(f"bolumler/{ad}", exist_ok=True)
        json.dump(b, open(f"bolumler/{ad}/bolum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        yollar.append(ad)
        print(ad, "·", s["soyleyen"], "·", s["soz"][:60])
    return yollar


if __name__ == "__main__":
    # python3 soz_hazirla.py 2 --saat 08:30,22:30  → bugünün (İstanbul) o saatlerine takvim
    from datetime import datetime, timedelta, timezone
    saat = None
    if "--saat" in sys.argv:
        gun = datetime.now(timezone(timedelta(hours=3))).date().isoformat()
        saat = [f"{gun}T{h}:00+03:00" for h in sys.argv[sys.argv.index("--saat") + 1].split(",")]
    for ad in hazirla(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1, saat):
        print("YENI", ad)
