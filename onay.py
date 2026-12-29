"""Telegram'dan gelen kararı işler ve iş akışına ne yapacağını söyler.

  python3 onay.py coz      -> GITHUB_OUTPUT satırları: bolum=…, asama=tahmin|senaryo|uret|yok, gonder=true|false
  python3 onay.py kaydet   -> kararı bolumler/<ad>/kararlar.jsonl dosyasına yazar, Telegram'a kısa cevap verir
  python3 onay.py baslik   -> commit başlığı

Kimlik biçimi: "s:<bölüm>" senaryo onayı, "v:<bölüm>" video onayı. Karar: onay | red | not.
Girdiler ortam değişkenlerinden okunur; bölüm adı yalnız küçük harf, rakam ve tire içerebilir.
"""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timezone

GUVENLI = re.compile(r"^[a-z0-9][a-z0-9-]{0,60}$")


def coz(ortam=os.environ) -> dict:
    kimlik = ortam.get("ONAY_KIMLIK") or ""
    if kimlik:                                           # Telegram'dan gelen karar
        tur, _, ad = kimlik.partition(":")
        karar = ortam.get("ONAY_KARAR") or ""
        if tur not in ("s", "v") or not GUVENLI.match(ad) or karar not in ("onay", "red", "not"):
            raise SystemExit(f"geçersiz onay: {kimlik!r} {karar!r}")
        if not os.path.exists(os.path.join("bolumler", ad, "bolum.json")):
            raise SystemExit(f"bölüm yok: {ad}")
        tekrar = zaten_karar_verildi(ad, "senaryo" if tur == "s" else "video", karar)
        asama = "yok" if tekrar else {("s", "onay"): "uret", ("v", "onay"): "yayinla"}.get((tur, karar), "yok")
        return {"bolum": ad, "tur": tur, "karar": karar, "asama": asama, "gonder": "true", "tekrar": tekrar}
    ad = ortam.get("GIRDI_BOLUM") or ""
    if not GUVENLI.match(ad):
        raise SystemExit(f"geçersiz bölüm adı: {ad!r}")
    asama = ortam.get("GIRDI_ASAMA") or "tahmin"
    if asama not in ("tahmin", "senaryo", "uret", "yayinla", "iptal", "denetle", "kapak"):
        raise SystemExit(f"geçersiz aşama: {asama!r}")
    if asama in ("iptal", "denetle", "kapak"):                      # silme ayrı adımda yapılır; hat çalışmaz
        asama = "yok"
    return {"bolum": ad, "tur": "", "karar": "", "asama": asama,
            "gonder": "false" if ortam.get("GIRDI_GONDER") == "false" else "true"}


def zaten_karar_verildi(ad: str, tur: str, karar: str = "") -> bool:
    """Son kayıt bu tür için zaten onay ya da red ise ikinci basış yok sayılır.
    Yalnız istisna: video onaylanmış ama yayına hiç gönderilememişse (yayin.jsonl yok) yeniden denenir."""
    yol = os.path.join("bolumler", ad, "kararlar.jsonl")
    if not os.path.exists(yol):
        return False
    son = None
    for satir in open(yol, encoding="utf-8"):
        try:
            k = json.loads(satir)
        except ValueError:
            continue
        if k.get("tur") == tur:
            son = k.get("karar")
    if son == "red":
        return True
    if son != "onay":
        return False
    if tur == "video" and karar == "red":                # onaylı videoda red = yayını durdur
        return False
    if tur == "video":
        return os.path.exists(os.path.join("bolumler", ad, "yayin.jsonl")) and yayinda_mi(ad)
    return True


def durdur(ad: str) -> str:
    """Takvimde bekleyen gönderileri Postproxy'den siler (Instagram ve öteki hesaplar). Çıkmış olana dokunmaz."""
    import paylas

    silinen = cikmis = 0
    for dosya in ("yayin.jsonl", "dagitim.jsonl"):
        yol = os.path.join("bolumler", ad, dosya)
        for k in [json.loads(s) for s in open(yol, encoding="utf-8") if s.strip()] if os.path.exists(yol) else []:
            if k.get("iptal") or not isinstance(k.get("postproxy"), str):
                continue
            if k.get("zaman") and datetime.fromisoformat(k["zaman"]) > datetime.now(timezone.utc):
                paylas.iptal(ad, k["postproxy"], dosya)
                silinen += 1
            else:
                cikmis += 1
    if silinen:
        return "Durduruldu, yayınlanmayacak."
    return "Bu zaten yayınlandı; kaldırılmasını istersen sohbete yaz." if cikmis else CEVAP[("v", "red")]


def otomatik(ad: str) -> None:
    """Kart, Yasin'in verdiği yetkiyle (ayar.yayin.kart_onay = otomatik) onaylı sayılır; paylas.py takvime koyar."""
    if not GUVENLI.match(ad):
        raise SystemExit(f"geçersiz bölüm adı: {ad!r}")
    kayit = {"zaman": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tur": "video", "karar": "onay", "not": "otomatik (Yasin'in yetkisi, 29.12.2026)"}
    with open(os.path.join("bolumler", ad, "kararlar.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")


def yayinda_mi(ad: str) -> bool:
    """Son onaydan sonra Postproxy kaydı yazılmış mı (yayin.jsonl'deki 'kayit' zamanı ya da eski kayıtlarda varlık)."""
    kayitlar = [json.loads(s) for s in open(os.path.join("bolumler", ad, "yayin.jsonl"), encoding="utf-8") if s.strip()]
    return any(not k.get("iptal") for k in kayitlar)


CEVAP = {
    ("s", "onay"): "Senaryo onaylandı. Üretim başladı; video hazır olunca buraya gelecek.",
    ("s", "red"): "Senaryo reddedildi. Bölüm üretilmeyecek.",
    ("s", "not"): "Notun kaydedildi. Senaryo düzeltilip yeniden onaya gelecek.",
    ("v", "onay"): "Video onaylandı; Postproxy'ye gönderiliyor.",
    ("v", "red"): "Video reddedildi.",
    ("v", "not"): "Notun kaydedildi. Video düzeltilip yeniden onaya gelecek.",
}


def kaydet(ortam=os.environ) -> dict:
    i = coz(ortam)
    if i.get("tekrar"):
        return {**i, "tekrar": True}
    kayit = {"zaman": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "tur": "senaryo" if i["tur"] == "s" else "video", "karar": i["karar"],
             "not": (ortam.get("ONAY_NOT") or "")[:2000]}
    with open(os.path.join("bolumler", i["bolum"], "kararlar.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")
    return {**i, **kayit}


if __name__ == "__main__":
    komut = sys.argv[1] if len(sys.argv) > 1 else "coz"
    if komut == "otomatik":
        otomatik(sys.argv[2])
    elif komut == "coz":
        s = coz()
        print("\n".join(f"{k}={s[k]}" for k in ("bolum", "asama", "gonder")))
    elif komut == "kaydet":
        s = kaydet()
        if os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"):
            import bekleyen
            import telegram

            tur = s["tur"] if s["tur"] in ("s", "v") else ("s" if s["tur"] == "senaryo" else "v")
            if s.get("tekrar"):
                telegram.mesaj(f"{s['bolum']}: bu karar zaten verilmişti; ikinci basış yok sayıldı.")
            elif tur == "v" and s["karar"] == "red":
                telegram.mesaj(f"{s['bolum']}: " + durdur(s["bolum"]))
            else:
                telegram.mesaj(f"{s['bolum']}: " + CEVAP[(tur, s["karar"])])
            if tur == "v" and s["karar"] in ("onay", "red"):
                bekleyen.karar_verildi(bekleyen.son_video_mesaji(os.path.join("bolumler", s["bolum"])))
    elif komut == "baslik":
        s = coz()
        print(f"{s['bolum']} {'senaryo' if s['tur'] == 's' else 'video'} {s['karar']}")
