"""Performans ölçümü (salt okunur): Postproxy'deki yayınlanmış gönderiler + istatistikleri + profil serisi.

  python3 olcum.py            → konular/olcum/gonderiler.json ve profil.json yazar, özet basar
Gönderi, bolumler/<ad>/yayin.jsonl'deki Postproxy kimliğiyle bölüme bağlanır.
"""
from __future__ import annotations

import glob
import json
import os
from datetime import datetime, timezone

import requests

from paylas import API, KOK


def al(yol: str, **p) -> dict:
    r = requests.get(f"{API}{yol}", params=p, timeout=60,
                     headers={"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"})
    if r.status_code >= 400:
        raise SystemExit(f"Postproxy {yol} {r.status_code}: {r.text[:300]}")
    return r.json()


def bolumler() -> dict[str, str]:
    out = {}
    for y in glob.glob(os.path.join(KOK, "bolumler", "*", "yayin.jsonl")):
        for s in open(y, encoding="utf-8"):
            if s.strip():
                out[str(json.loads(s).get("postproxy"))] = os.path.basename(os.path.dirname(y))
    return out


def topla() -> dict:
    adlar, gonderi, sayfa = bolumler(), {}, 1
    while sayfa < 20:
        d = al("/posts", page=sayfa, per_page=50).get("data") or []
        for g in d:
            p = (g.get("platforms") or [{}])[0]
            gonderi[g["id"]] = {"bolum": adlar.get(g["id"]), "durum": g.get("status"), "platform_durum": p.get("status"),
                                "hata": p.get("error"), "zaman": g.get("scheduled_at") or g.get("created_at"),
                                "baglanti": p.get("permalink"), "ilk_satir": (g.get("body") or "").split("\n")[0][:90]}
        if len(d) < 50:
            break
        sayfa += 1
    idler = [i for i, g in gonderi.items() if g["platform_durum"] == "published"]
    for k in range(0, len(idler), 25):
        veri = al("/posts/stats", post_ids=",".join(idler[k:k + 25])).get("data") or {}
        for i, v in veri.items():
            kay = ((v.get("platforms") or [{}])[0].get("records") or [])
            if kay:
                gonderi[i].update({"olcum": kay[-1].get("stats"), "ham": kay[-1].get("raw_stats"),
                                   "olcum_zamani": kay[-1].get("recorded_at"), "olcum_sayisi": len(kay)})
    return gonderi


if __name__ == "__main__":
    os.makedirs(os.path.join(KOK, "konular", "olcum"), exist_ok=True)
    g = topla()
    json.dump({"alindi": datetime.now(timezone.utc).isoformat(timespec="seconds"), "gonderiler": g},
              open(os.path.join(KOK, "konular", "olcum", "gonderiler.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pid = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))["yayin"]["profiller"][0]
    pr = al(f"/profiles/{pid}/stats")
    json.dump(pr, open(os.path.join(KOK, "konular", "olcum", "profil.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(g), "gönderi;", sum(1 for x in g.values() if x.get("olcum")), "ölçümlü")
