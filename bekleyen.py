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


def kayit_yaz(bolum_klasoru: str, tur: str, karar: str, mesaj_id: int | None = None) -> None:
    kayit = {"zaman": datetime.now(timezone.utc).isoformat(timespec="seconds"), "tur": tur, "karar": karar, "not": ""}
    if mesaj_id:
        kayit["mesaj_id"] = mesaj_id
    with open(os.path.join(bolum_klasoru, "kararlar.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")


def son_video_mesaji(bolum_klasoru: str) -> int | None:
    """Onaya gönderilen son videonun Telegram mesaj kimliği (düğmeleri kaldırmak, sabitlemeyi açmak için)."""
    yol = os.path.join(bolum_klasoru, "kararlar.jsonl")
    if not os.path.exists(yol):
        return None
    son = None
    for satir in open(yol, encoding="utf-8"):
        try:
            k = json.loads(satir)
        except ValueError:
            continue
        if k.get("tur") == "video" and k.get("karar") == "bekliyor" and k.get("mesaj_id"):
            son = k["mesaj_id"]
    return son


def sabitle(mesaj_id: int) -> None:
    import telegram

    try:
        telegram._cagir("pinChatMessage", {"chat_id": os.environ["TELEGRAM_CHAT_ID"], "message_id": mesaj_id,
                                           "disable_notification": "true"})
    except RuntimeError as e:
        print("video sabitlenemedi:", e)


def karar_verildi(mesaj_id: int | None) -> None:
    """Karar verilen videonun düğmelerini kaldırır ve sabitlemesini açar; ikinci kez basılamaz."""
    if not mesaj_id:
        return
    import telegram

    sohbet = os.environ["TELEGRAM_CHAT_ID"]
    for yontem, veri in (("editMessageReplyMarkup", {"chat_id": sohbet, "message_id": mesaj_id,
                                                      "reply_markup": json.dumps({"inline_keyboard": []})}),
                         ("unpinChatMessage", {"chat_id": sohbet, "message_id": mesaj_id})):
        try:
            telegram._cagir(yontem, veri)
        except RuntimeError as e:
            print(yontem, "yapılamadı:", e)


def kapandi(klasor: str) -> bool:
    """Karar kaydı "bekliyor" kalsa da artık onay beklemeyen: takvimde/yayında, iptal, arşivde ya da kart günü geçmiş."""
    try:
        b = json.load(open(os.path.join(klasor, "bolum.json"), encoding="utf-8"))
    except (OSError, ValueError):
        b = {}
    if b.get("iptal") or b.get("arsiv"):
        return True
    yol = os.path.join(klasor, "yayin.jsonl")
    if os.path.exists(yol) and any(not json.loads(s).get("iptal") for s in open(yol, encoding="utf-8") if s.strip()):
        return True
    z = b.get("yayin_zamani")
    return bool(b.get("tur") == "soz" and z and datetime.fromisoformat(z) < datetime.now(timezone.utc))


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
        klasor = os.path.dirname(yol)
        if son and son.get("karar") in ("bekliyor", "not") and not kapandi(klasor):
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


def sabitleri_esitle(kok: str = "bolumler") -> None:
    """Sohbetteki bütün sabitleri kaldırır, yalnız onay bekleyen videoları yeniden sabitler.
    Onaylanan/reddedilen video ne olursa olsun sabitte kalmaz (karar anında unpin kaçmış olsa bile)."""
    import telegram

    try:
        telegram._cagir("unpinAllChatMessages", {"chat_id": os.environ["TELEGRAM_CHAT_ID"]})
    except RuntimeError as e:
        print("sabitler kaldırılamadı:", e)
        return
    for klasor, _ in bekleyenler(kok):
        mid = son_video_mesaji(klasor)
        if mid:
            sabitle(mid)


def guncelle(liste: list[tuple[str, str]]) -> None:
    """Eski düzenden kalan sabit özet mesajını siler. Artık onay bekleyen videoların kendisi sabitlenir:
    sabit çubuğuna dokununca doğrudan videoya gidilir; karar verilince sabitleme kalkar."""
    import telegram

    sabitleri_esitle()
    if not os.path.exists(MESAJ_DOSYASI):
        return
    onceki = json.load(open(MESAJ_DOSYASI, encoding="utf-8"))
    if onceki.get("mesaj_id"):
        for yontem in ("unpinChatMessage", "deleteMessage"):
            try:
                telegram._cagir(yontem, {"chat_id": os.environ["TELEGRAM_CHAT_ID"], "message_id": onceki["mesaj_id"]})
            except RuntimeError as e:
                print(yontem, "yapılamadı:", e)
    os.remove(MESAJ_DOSYASI)


if __name__ == "__main__":
    komut = sys.argv[1] if len(sys.argv) > 1 else "liste"
    liste = bekleyenler()
    if komut == "guncelle":
        if not (os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID")):
            raise SystemExit("Telegram anahtarı yok")
        guncelle(liste)
    print(metin(liste))
