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
    for y in glob.glob(os.path.join(KOK, "bolumler", "*", "yayin.jsonl")) + glob.glob(os.path.join(KOK, "bolumler", "*", "dagitim.jsonl")):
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
            gonderi[g["id"]] = {"bolum": adlar.get(g["id"]), "durum": g.get("status"), "platform": p.get("platform"), "platform_durum": p.get("status"),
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


def cikmayanlar(gonderi: dict, simdi: datetime) -> list[tuple[str, str]]:
    """Saati 10 dakikadan fazla geçtiği hâlde Instagram'da yayınlanmamış kayıtlar: [(postproxy kimliği, bölüm)]."""
    from hikaye import kayitlar
    out = [(k["postproxy"], f"{k['bolum']} (hikâye)") for k in kayitlar() if not k.get("iptal") and 600 < (simdi - datetime.fromisoformat(k["zaman"])).total_seconds() < 3 * 86400
           and (gonderi.get(k["postproxy"]) or {}).get("platform_durum") != "published"]
    for y in glob.glob(os.path.join(KOK, "bolumler", "*", "yayin.jsonl")) + glob.glob(os.path.join(KOK, "bolumler", "*", "dagitim.jsonl")):
        for satir in open(y, encoding="utf-8"):
            k = json.loads(satir) if satir.strip() else {}
            kim = k.get("postproxy")
            if k.get("iptal") or k.get("taslak") or not k.get("zaman") or not isinstance(kim, str):
                continue
            gecen = (simdi - datetime.fromisoformat(k["zaman"])).total_seconds()
            if 600 < gecen < 3 * 86400 and (gonderi.get(kim) or {}).get("platform_durum") != "published":
                out.append((kim, os.path.basename(os.path.dirname(y)) + (f" ({k['platform']})" if k.get("platform") else "")))
    return out


def baglanti_denetimi(gonderi: dict) -> list[str]:
    """Zâviye grubundaki bağlı hesaplar ile takvimdeki gönderiler hâlâ eşleşiyor mu (hesap yeniden bağlanınca bozulabilir)."""
    ana = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))["yayin"]["profiller"][0]
    P = al("/profiles").get("data") or []
    grup = next((x.get("profile_group_id") for x in P if x["id"] == ana), None)
    if not grup:
        return ["Instagram hesabımızın kimliği Postproxy'de yok (yeniden bağlanınca değişmiş)"]
    bizim, sorun = {x.get("platform"): x for x in P if x.get("profile_group_id") == grup}, []
    for pl, x in sorted(bizim.items()):
        print("bağlı:", pl, x["id"], x.get("status"), x.get("expires_at"))
    bekleyen = {}
    for i, g in gonderi.items():
        if g["platform_durum"] == "pending":
            bekleyen.setdefault(g["platform"], []).append(i)
    for pl, idler in sorted(bekleyen.items()):
        x = bizim.get(pl)
        if not x or (x.get("status") or "active") not in ("active", "connected"):
            sorun.append(f"{pl}: {len(idler)} gönderi bekliyor ama hesap bağlı değil ({(x or {}).get('status')})"); continue
        ilk = al(f"/posts/{idler[-1]}"); oge = (ilk.get("platforms") or [{}])[0]
        print("bekleyen:", pl, len(idler), "örnek", idler[-1], {k: v for k, v in oge.items() if k not in ("insights", "params")})
        if pl == "facebook":                             # kişisel profile değil, Zâviye sayfasına gitmeli
            sayfa = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))["dagitim"]["facebook"]["sayfa"]
            yerler = [str(y.get("id")) for y in al(f"/profiles/{x['id']}/placements").get("data") or []]
            hedef = {str((((al(f"/posts/{i}").get("platforms") or [{}])[0].get("params")) or {}).get("page_id")) for i in idler}
            print("facebook sayfası erişimde:", sayfa in yerler, "| gönderilerin hedefi:", hedef)
            if sayfa not in yerler or hedef != {sayfa}:
                sorun.append(f"facebook: Zâviye sayfası erişimde değil ya da gönderi hedefi farklı ({hedef})")
        kim = oge.get("profile_id") or (oge.get("profile") or {}).get("id")
        if kim and kim != x["id"]:
            sorun.append(f"{pl}: bekleyen gönderiler eski hesap kimliğinde ({kim}), yenisi {x['id']}")
    return sorun


if __name__ == "__main__":
    os.makedirs(os.path.join(KOK, "konular", "olcum"), exist_ok=True)
    g = topla()
    json.dump({"alindi": datetime.now(timezone.utc).isoformat(timespec="seconds"), "gonderiler": g},
              open(os.path.join(KOK, "konular", "olcum", "gonderiler.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pid = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))["yayin"]["profiller"][0]
    pr = al(f"/profiles/{pid}/stats")
    json.dump(pr, open(os.path.join(KOK, "konular", "olcum", "profil.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(g), "gönderi;", sum(1 for x in g.values() if x.get("olcum")), "ölçümlü")
    bag = baglanti_denetimi(g)
    print("bağlantı sorunu:", bag or "yok")
    # yayın denetimi: her aksama bir kez haber verilir
    yol = os.path.join(KOK, "konular", "olcum", "uyarilan.json")
    eski = json.load(open(yol)) if os.path.exists(yol) else []
    yeni = [(k, ad) for k, ad in cikmayanlar(g, datetime.now(timezone.utc)) if k not in eski]
    if yeni:
        import telegram
        telegram.mesaj("⚠️ Saati geçti ama yayınlanmadı:\n" + "\n".join("• " + ad for _, ad in yeni))
        json.dump(eski + [k for k, _ in yeni], open(yol, "w"))
    print("yayınlanmayan:", [ad for _, ad in yeni] or "yok")
