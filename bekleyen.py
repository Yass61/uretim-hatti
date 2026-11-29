"""Telegram'da sabit tutulan «onay bekleyenler» mesajı.

  python3 bekleyen.py guncelle   -> listeyi hesaplar; mesaj yoksa gönderip sabitler, varsa düzenler
  python3 bekleyen.py liste      -> yalnız listeyi yazar (ağ yok)

Bir videonun kararı bolumler/<ad>/kararlar.jsonl'dedir. Telegram'a gönderilince «bekliyor» kaydı yazılır;
onay/red gelince liste kendiliğinden kısalır. Düzeltme notu (not) gelen video yeniden onaya geleceği için bekleyen sayılır.
Sabit mesajın kimliği konular/bekleyen_mesaj.json içinde durur.
"""
from __future__ import annotations

import glob
import json
import os
import sys
from datetime import datetime, timedelta, timezone

MESAJ_DOSYASI = os.path.join("konular", "bekleyen_mesaj.json")


def kayit_yaz(bolum_klasoru: str, tur: str, karar: str) -> None:
    with open(os.path.join(bolum_klasoru, "kararlar.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"zaman": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tur": tur,
                            "karar": karar, "not": ""}, ensure_ascii=False) + "\n")


def bekleyenler(kok: str = "bolumler") -> list[tuple[str, str]]:
    sonuc = []
    for yol in sorted(glob.glob(os.path.join(kok, "*", "kararlar.jsonl"))):
        son = None
        with open(yol, encoding="utf-8") as f:
            for satir in f:
                try:
                    k = json.loads(satir)
                except ValueError:
                    continue
                if k.get("tur") == "video":
                    son = k
        if son and son.get("karar") in ("bekliyor", "not"):
            klasor = os.path.dirname(yol)
            try:
                baslik = json.load(open(os.path.join(klasor, "bolum.json"), encoding="utf-8")).get("baslik", "")
            except (OSError, ValueError):
                baslik = ""
            sonuc.append((os.path.basename(klasor), baslik or os.path.basename(klasor)))
    return sonuc


def maliyet_satiri() -> str:
    try:
        import maliyet

        ayar = json.load(open("ayar.json", encoding="utf-8"))
        return maliyet.satir(float(ayar.get("aylik_butce_usd", 15)))
    except (OSError, ValueError):
        return ""


def metin(liste: list[tuple[str, str]], simdi: datetime | None = None) -> str:
    simdi = (simdi or datetime.now(timezone.utc)).astimezone(timezone(timedelta(hours=3)))
    saat = simdi.strftime("%d.%m %H:%M")
    if not liste:
        return f"✅ Onay bekleyen video yok\n{maliyet_satiri()}\n(güncelleme {saat})"
    satirlar = [f"⏳ ONAY BEKLEYEN VİDEOLAR ({len(liste)})", ""]
    satirlar += [f"{i}. {baslik}" for i, (_, baslik) in enumerate(liste, 1)]
    satirlar += ["", "Videolar sohbetin yukarısında; düğmelerle onaylayabilirsin.", maliyet_satiri(), f"(güncelleme {saat})"]
    return "\n".join(satirlar)


def guncelle(liste: list[tuple[str, str]]) -> bool:
    import telegram

    govde = metin(liste)
    sohbet = os.environ["TELEGRAM_CHAT_ID"]
    onceki = {}
    if os.path.exists(MESAJ_DOSYASI):
        onceki = json.load(open(MESAJ_DOSYASI, encoding="utf-8"))
    if onceki.get("mesaj_id"):
        try:
            telegram._cagir("editMessageText", {"chat_id": sohbet, "message_id": onceki["mesaj_id"], "text": govde})
            return False
        except RuntimeError as e:
            if "not modified" in str(e):
                return False
            print("sabit mesaj düzenlenemedi, yenisi gönderilecek:", e)
    yeni = telegram._cagir("sendMessage", {"chat_id": sohbet, "text": govde})
    try:
        telegram._cagir("pinChatMessage", {"chat_id": sohbet, "message_id": yeni["message_id"],
                                           "disable_notification": "true"})
    except RuntimeError as e:
        print("mesaj sabitlenemedi:", e)
    os.makedirs("konular", exist_ok=True)
    json.dump({"mesaj_id": yeni["message_id"]}, open(MESAJ_DOSYASI, "w", encoding="utf-8"))
    return True


if __name__ == "__main__":
    komut = sys.argv[1] if len(sys.argv) > 1 else "liste"
    liste = bekleyenler()
    if komut == "guncelle":
        if not (os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID")):
            raise SystemExit("Telegram anahtarı yok")
        guncelle(liste)
    print(metin(liste))
