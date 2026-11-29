"""Aylık maliyet defteri: konular/maliyet.jsonl (her üretilen video için bir satır).

Her bölüm kendi bütçesine (ayar.butce_usd) bağlıdır; bu dosya ayın toplamını izler.
Ay toplamı ayar.aylik_butce_usd değerinin %80'ini geçince Telegram'a bir kez uyarı gider.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone

DOSYA = os.path.join("konular", "maliyet.jsonl")
TR = timezone(timedelta(hours=3))


def _ay(zaman: datetime | None = None) -> str:
    return (zaman or datetime.now(TR)).astimezone(TR).strftime("%Y-%m")


def kayitlar() -> list[dict]:
    if not os.path.exists(DOSYA):
        return []
    return [json.loads(s) for s in open(DOSYA, encoding="utf-8") if s.strip()]


def ay_toplami(ay: str | None = None) -> float:
    ay = ay or _ay()
    return round(sum(k["usd"] for k in kayitlar() if k.get("ay") == ay), 4)


def yaz(bolum: str, usd: float, aylik_butce: float) -> str | None:
    """Kaydı ekler. Eşik (%80 ya da %100) bu kayıtla aşıldıysa uyarı metnini döndürür."""
    once = ay_toplami()
    os.makedirs("konular", exist_ok=True)
    with open(DOSYA, "a", encoding="utf-8") as f:
        f.write(json.dumps({"ay": _ay(), "bolum": bolum, "usd": round(usd, 4),
                            "zaman": datetime.now(TR).isoformat(timespec="seconds")}, ensure_ascii=False) + "\n")
    sonra = once + usd
    for oran, ad in ((1.0, "tamamı"), (0.8, "%80'i")):
        if once < aylik_butce * oran <= sonra:
            return f"⚠️ Bu ayın üretim bütçesinin {ad} kullanıldı: {sonra:.2f} / {aylik_butce:.0f} USD."
    return None


def satir(aylik_butce: float) -> str:
    return f"Bu ay üretim maliyeti: {ay_toplami():.2f} / {aylik_butce:.0f} USD"
