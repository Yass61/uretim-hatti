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


def hazirla(adet: int) -> list[str]:
    sozler = json.load(open(KAYNAK, encoding="utf-8"))
    eski = kullanilan()
    sira = sorted([s for s in sozler if s["no"] not in eski], key=lambda s: (-s["puan"], s["no"]))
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
        os.makedirs(f"bolumler/{ad}", exist_ok=True)
        json.dump(b, open(f"bolumler/{ad}/bolum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        yollar.append(ad)
        print(ad, "·", s["soyleyen"], "·", s["soz"][:60])
    return yollar


if __name__ == "__main__":
    hazirla(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
