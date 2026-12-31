"""konular/soz-kartlari.json'dan sıradaki söz kartı bölümlerini açar.

python3 soz_hazirla.py 3   → kullanılmamış en yüksek puanlı 3 söz (aynı kişi art arda gelmez)
Günde 3 kart açılıyorsa ortadaki (2.) yer ayet kartıdır (konular/ayet-kartlari.json, denetlenmiş, sırayla);
ayet havuzu biterse o yer de söz kartı olur.
Arka plan ve ezgi kütüphanede sırayla döner. Kullanılan sözler bolumler/soz-NNN klasörlerinden anlaşılır.
"""
from __future__ import annotations

import glob
import json
import os
import sys

KAYNAK = "konular/soz-kartlari.json"
AYET = "konular/ayet-kartlari.json"
HADIS = "konular/hadis-kartlari.json"


def hadis_sec() -> dict | None:
    if not os.path.exists(HADIS):
        return None
    eski = {b.get("hadis_no") for b in _kartlar("hadis-*")}
    havuz = [h for h in json.load(open(HADIS, encoding="utf-8")) if h.get("denetlendi") and h.get("aciklama_denetlendi") and not h.get("cikar")
             and h["no"] not in eski]
    return sorted(havuz, key=lambda h: (h.get("sira", 999), -h.get("puan", 0), h["no"]))[0] if havuz else None


def hadis_bolumu(h: dict, arka: str, ezgi: str) -> dict:
    return {"tur": "soz", "hadis_no": h["no"], "giris": ((h["baglam"].strip() + " ") if h.get("baglam") else "") + "Peygamberimiz (s.a.v.) buyurdu:",
            "soyleyen": "Peygamberimiz (s.a.v.)", "soz": h["metin"], "tefekkur": h.get("tefekkur", ""),
            "kaynak": h["kaynak"], "kaynak_ekran": h.get("kaynak_ekran") or h["kaynak"], "arapca": h.get("arapca", ""),
            "arkaplan": arka, "ezgi": ezgi, "baslik": f"Hadis: {h['konu']}",
            "kanca": h.get("kanca", ""),
            "paylasim_metni": f"Hadis-i şerif · {h['konu']}\n{h.get('kaynak_ekran') or h['kaynak']} · {h.get('derece', 'sahih').split('(')[0].split(';')[0].strip()}",
            "etiketler": ["hadis", "sünnet", "zaviye", h["konu"].replace(" ", "").lower()],
            **({"aciklama": h["aciklama"]} if h.get("aciklama") else {})}


def tilavet_kunyesi() -> str:
    """Seçili okuyucunun açıklamaya yazılacak künyesi; dayanağı yoksa boş (o zaman âyet kartı açılmaz, konular/TILAVET_IZNI.md)."""
    import tilavet
    return tilavet.KUNYE.get(json.load(open("ayar.json", encoding="utf-8")).get("tilavet", {}).get("okuyucu"), "")


def ayet_sec(adet: int) -> list[dict]:
    if not os.path.exists(AYET) or not tilavet_kunyesi():
        return []
    eski = {b.get("ayet_no") for b in _kartlar("ayet-*")}
    havuz = [a for a in json.load(open(AYET, encoding="utf-8")) if a.get("denetlendi") and a.get("aciklama_denetlendi") and not a.get("cikar")
             and a["no"] not in eski]
    return sorted(havuz, key=lambda a: (a.get("sira", 999), a["no"]))[:adet]


def ayet_bolumu(a: dict, arka: str) -> dict:
    etiket = "Nüzul sebebi" if a.get("not_turu") == "nüzul" else "Tefsir"
    ayet_yazi = f"{a['ayet_bas']}" + (f"-{a['ayet_son']}" if a["ayet_son"] > a["ayet_bas"] else "")
    return {"tur": "soz", "ayet_no": a["no"], "ayet": [a["sure_no"], a["ayet_bas"], a["ayet_son"]],
            "sure_adi": a["sure_adi"], "meal": a["meal"], "not_turu": a.get("not_turu", "tefsir"), "not": a["not"],
            "kaynak": a["kaynak"], "kaynak_ekran": a.get("kaynak_ekran") or a["kaynak"], "arkaplan": arka,
            "baslik": a.get("baslik") or a["sure_adi"], "soyleyen": f"{a['sure_adi']}, {ayet_yazi}. ayet",
            "kanca": a.get("kanca", ""),
            "paylasim_metni": f"{a['sure_adi']}, {ayet_yazi}. ayet\n{etiket}: {a.get('kaynak_ekran') or a['kaynak']}",
            "kaynak_satirlari": [tilavet_kunyesi()],
            "etiketler": ["kuran", "tefsir", "zaviye", a["sure_adi"].split()[0].lower()],
            **({"aciklama": a["aciklama"]} if a.get("aciklama") else {})}


def _kartlar(desen: str) -> list[dict]:
    """İptal edilmemiş kartlar (iptal edilen kartın sözü/ayeti/hadisi havuza geri döner)."""
    out = []
    for p in glob.glob(f"bolumler/{desen}/bolum.json"):
        b = json.load(open(p, encoding="utf-8"))
        if not b.get("iptal"):
            out.append(b)
    return out


def kullanilan() -> set[int]:
    return {b.get("soz_no") for b in _kartlar("soz-*")}


def gun_dolu(gun: str) -> bool:
    """O güne (YYYY-AA-GG) hazırlanmış kart varsa aynı gün için yeniden kart açılmaz."""
    return any(b.get("yayin_zamani", "").startswith(gun) for d in ("soz-*", "ayet-*", "hadis-*") for b in _kartlar(d))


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
    for d in ("soz-*", "ayet-*", "hadis-*"):              # onay bekleyen kartların saatleri de dolu sayılır
        for b in _kartlar(d):
            if b.get("yayin_zamani"):
                dolu.add(b["yayin_zamani"][:16])
    t = datetime.fromisoformat(z)
    while t.isoformat()[:16] in dolu:
        t += timedelta(minutes=30)
    return t.isoformat()


# Yasin, 31.12.2026: 14 Şubat'a kadar hiçbir paylaşım saati boş kalmasın. 4 Ocak'tan itibaren günde dört yer:
# 08:30, 13:00, 19:00, 21:30. Elle takvime konan kart ya da dizi bölümü hangi yeri tuttuysa o yer atlanır, kalanını
# havuz doldurur. 14 Şubat'tan sonra yalnız 08:30 ve 21:30 (yeni karar gelene kadar).
PLAN_BASI = "2027-01-04"
DOLU_SON = "2027-02-14"
GECE = {0: "ayet", 1: "hadis", 2: "ayet", 3: "hadis", 4: "ayet", 5: "hadis", 6: "ayet"}   # 21:30; anahtar: haftanın günü (0 = Pazartesi)


def takvim_saatleri(gun: str) -> list[str]:
    """O gün takvime girmiş paylaşımların saatleri (bölüm başına son kayıt; ertelenen eski saatini tutmaz)."""
    out = []
    for y in glob.glob("bolumler/*/yayin.jsonl"):
        son = ""
        for satir in open(y, encoding="utf-8"):
            try:
                k = json.loads(satir)
                son = "" if k.get("iptal") else k.get("zaman") or son
            except ValueError:
                pass
        if son.startswith(gun):
            out.append(son[11:16])
    return sorted(out)


def _yakin(a: str, b: str) -> bool:
    dk = lambda s: int(s[:2]) * 60 + int(s[3:5])
    return abs(dk(a) - dk(b)) <= 60


def gun_plani(gun: str, dolu: list[str] | None = None) -> tuple[list[str], list[str] | None]:
    """(saatler, türler): günün yerlerinden, takvimde bir saat yakınında paylaşım olmayanlar."""
    from datetime import date
    if gun < PLAN_BASI:
        # 29.12.2026 ölçümü: söz kartları 7-19 bin, hadis ve ayet 193-270 izlendi; 31.12'den diziye kadar 13:00'te de söz.
        yerler = [("08:30", "soz"), ("13:00", "soz"), ("22:30", "soz")]
        if gun < "2026-12-31":
            return [s for s, _ in yerler], None
    else:
        yerler = [("08:30", "soz"), ("13:00", "soz"), ("19:00", "soz"), ("21:30", GECE[date.fromisoformat(gun).weekday()])]
        if gun > DOLU_SON:
            yerler = [yerler[0], yerler[3]]
    yerler = [(s, t) for s, t in yerler if not any(_yakin(s, d) for d in dolu or [])]
    return [s for s, _ in yerler], [t for _, t in yerler]


def hazirla(adet: int, saatler: list[str] | None = None, turler: list[str] | None = None) -> list[str]:
    if adet < 1:
        return []
    if saatler and gun_dolu(saatler[0][:10]):
        print(f"{saatler[0][:10]} için kartlar zaten hazır; yeni kart açılmadı.")
        return []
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
    if turler:                                           # haftalık plan: her saatin türü belli; havuz boşsa söz
        yedek, secilen = list(secilen), []
        for t in turler:
            k = (ayet_sec(1) or [None])[0] if t == "ayet" else hadis_sec() if t == "hadis" else None
            secilen.append({f"_{t}": k} if k else yedek.pop(0))
    elif adet >= 3:                                      # orta yer: günler arasında ayet / hadis dönüşümlü
        ayetler, hadis = ayet_sec(1), hadis_sec()
        sira_ = [{"_ayet": ayetler[0]}] if ayetler else []
        if hadis:
            hadis_once = len(_kartlar("hadis-*")) < len(_kartlar("ayet-*"))
            sira_.insert(0 if hadis_once else len(sira_), {"_hadis": hadis})
        if sira_:
            secilen.insert(1, sira_[0])
            secilen = secilen[:adet]
    yollar = []
    for s in secilen:
        if "_hadis" in s:
            n = len(glob.glob("bolumler/hadis-*")) + 1
            ad = f"hadis-{n:03d}"
            b = hadis_bolumu(s["_hadis"], arka[(sayac + n + 3) % len(arka)], ezgi[(sayac + n) % len(ezgi)])
            if saatler:
                b["yayin_zamani"] = bos_saat(saatler[len(yollar) % len(saatler)])
            os.makedirs(f"bolumler/{ad}", exist_ok=True)
            json.dump(b, open(f"bolumler/{ad}/bolum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            yollar.append(ad)
            print(ad, "·", b["soz"][:60])
            continue
        if "_ayet" in s:
            n = len(glob.glob("bolumler/ayet-*")) + 1
            ad = f"ayet-{n:03d}"
            b = ayet_bolumu(s["_ayet"], arka[(sayac + n) % len(arka)])
            if saatler:
                b["yayin_zamani"] = bos_saat(saatler[len(yollar) % len(saatler)])
            os.makedirs(f"bolumler/{ad}", exist_ok=True)
            json.dump(b, open(f"bolumler/{ad}/bolum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            yollar.append(ad)
            print(ad, "·", b["soyleyen"])
            continue
        sayac += 1
        ad = f"soz-{sayac:03d}"
        b = {"tur": "soz", "soz_no": s["no"],
             **({"giris": f"{s['soyleyen']}, {s['baglam']} şöyle der:"} if s.get("baglam") else {}), "baslik": f"{s['soyleyen']}: {s['konu']}",
             "soyleyen": s["soyleyen"], "soz": s["soz"], "tefekkur": s.get("tefekkur", ""),
             "kaynak": s["kaynak"], "kaynak_ekran": s.get("kaynak_ekran") or s["kaynak"], "arapca": s.get("arapca", ""),
             "arkaplan": arka[(sayac - 1) % len(arka)], "ezgi": ezgi[(sayac - 1) % len(ezgi)],
             "paylasim_metni": f"{s['soyleyen']}\n{s.get('kaynak_ekran') or s['kaynak']}",
             "etiketler": ["tasavvuf", "hikmet", "zaviye", s["konu"].replace(" ", "").replace("â", "a")],
             **({"aciklama": s["aciklama"]} if s.get("aciklama") else {})}
        if saatler:
            b["yayin_zamani"] = bos_saat(saatler[len(yollar) % len(saatler)])
        os.makedirs(f"bolumler/{ad}", exist_ok=True)
        json.dump(b, open(f"bolumler/{ad}/bolum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        yollar.append(ad)
        print(ad, "·", s["soyleyen"], "·", s["soz"][:60])
    return yollar


if __name__ == "__main__":
    # python3 soz_hazirla.py 3 --saat 08:30,13:00,22:30 [--yarin]  → bugünün/yarının (İstanbul) o saatlerine takvim
    from datetime import datetime, timedelta, timezone
    simdi = datetime.now(timezone(timedelta(hours=3)))
    # --yarin: akşam koşusu ertesi günü hazırlar; zamanlayıcı gece yarısından sonraya kayarsa (oldu: 21.12) aynı günü.
    gun = (simdi + timedelta(days=1 if ("--yarin" in sys.argv and simdi.hour >= 12) else 0)).date().isoformat()
    saat, turler = None, None
    adet = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1
    if "--plan" in sys.argv:
        saat, turler = gun_plani(gun, takvim_saatleri(gun))
        adet = len(saat)
    elif "--saat" in sys.argv:
        saat = sys.argv[sys.argv.index("--saat") + 1].split(",")
    for ad in hazirla(adet, [f"{gun}T{h}:00+03:00" for h in saat] if saat else None, turler):
        print("YENI", ad)
