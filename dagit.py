"""Hazır bölümü Instagram dışındaki hesaplara (Facebook sayfası, TikTok, YouTube) aynı yayın saatine koyar.

  python3 dagit.py <bölüm> [--deneme] [--platform facebook]

- Yalnız ayar.dagitim.<platform>.acik = true olan ve Instagram profilimizle AYNI Postproxy grubunda bağlı hesaba gider.
- Instagram gönderisine dokunmaz; her platforma ayrı gönderi açılır, kaydı bolumler/<ad>/dagitim.jsonl'e yazılır.
- Kayıtta olan platforma ikinci kez göndermez (çift gönderi olmaz).
- YouTube ana dili İngilizce: bolum.json'da "en" alanı ve uretim/video-en.mp4 yoksa YouTube atlanır.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
from datetime import datetime, timedelta, timezone

from paylas import API, KOK, aciklama, kapak_adresi

FB_REELS_SN = 90          # Postproxy/Facebook: Reel 3-90 sn; uzunu sayfa videosu olarak gider


def sure(video: str) -> float:
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                                capture_output=True, text=True, check=True).stdout.strip())


def alanlar(platform: str, bolum: dict, sn: float, kapak: str | None, ayar: dict, sayfa: str | None = None) -> list[tuple[str, str]]:
    def p(ad, deger): return (f"platforms[{platform}][{ad}]", str(deger))
    if platform == "facebook":
        if not sayfa:
            raise SystemExit("Facebook sayfa kimliği yok")
        a = [("post[body]", aciklama(bolum)), p("page_id", sayfa)]
        if sn <= FB_REELS_SN:
            a += [p("format", "reel"), p("title", bolum["baslik"]), p("made_with_ai", "true")]
        else:
            a += [p("format", "post")]
    elif platform == "tiktok":                      # yorum varsayılan kapalı gelir; açıyoruz
        a = [("post[body]", aciklama(bolum)), p("format", "video"), p("made_with_ai", "true"),
             p("disable_comment", "false"), p("privacy_status", "PUBLIC_TO_EVERYONE")]
    elif platform == "youtube":
        en = bolum["en"]
        a = [("post[body]", en["aciklama"][:5000]), p("title", en["baslik"][:100]), p("privacy_status", "public"),
             p("contains_synthetic_media", "true"), p("made_for_kids", "false"), p("category_id", ayar.get("kategori", "27"))]
        a += [(f"platforms[youtube][tags][]", t) for t in en.get("etiketler", [])]
        if ayar.get("liste"):
            a.append(p("playlist_id", ayar["liste"]))
        kapak = en.get("kapak")
    else:
        raise SystemExit(f"bilinmeyen platform: {platform}")
    return a + ([p("cover_url", kapak)] if kapak else [])


def hesap_sec(profiller: list[dict], ana: str, platform: str) -> str | None:
    """Instagram profilimizin grubundaki etkin hesap; başka kanalların (başka grup) hesabı asla seçilmez."""
    grup = next((x.get("profile_group_id") for x in profiller if x["id"] == ana), None)
    if not grup:
        raise SystemExit("Instagram profilimiz Postproxy listesinde yok")
    uygun = [x for x in profiller if x.get("platform") == platform and x.get("profile_group_id") == grup]
    if len(uygun) > 1:
        raise SystemExit(f"{platform}: aynı grupta {len(uygun)} hesap var, elle seçilmeli")
    return uygun[0]["id"] if uygun else None


def gonderilmis(klasor: str) -> set[str]:
    yol = os.path.join(klasor, "dagitim.jsonl")
    if not os.path.exists(yol):
        return set()
    k = [json.loads(s) for s in open(yol, encoding="utf-8") if s.strip()]
    return {x["platform"] for x in k if not x.get("iptal")}


def dagit(ad: str, deneme: bool = False, yalniz: str | None = None, zaman: str | None = None) -> list[str]:
    import requests

    klasor = os.path.join(KOK, "bolumler", ad)
    bolum = json.load(open(os.path.join(klasor, "bolum.json"), encoding="utf-8"))
    ayar = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))
    if zaman:                                        # Instagram'da çıkmış kart öteki hesapta kendi saatinde
        bolum["yayin_zamani"] = zaman
    if bolum.get("iptal") or bolum.get("arsiv"):
        raise SystemExit(f"{ad}: iptal ya da arşivde")
    if not os.path.exists(os.path.join(klasor, "yayin.jsonl")):
        raise SystemExit(f"{ad}: Instagram'da takvime girmemiş bölüm dağıtılmaz")
    acik = [p for p in ("facebook", "tiktok", "youtube")
            if ayar["dagitim"].get(p, {}).get("acik") and (not yalniz or p == yalniz)]
    bitti, rapor = gonderilmis(klasor), []
    b = {"Authorization": f"Bearer {os.environ.get('POSTPROXY_API_KEY', '')}"}
    profiller = None
    for platform in acik:
        if platform in bitti:
            rapor.append(f"{ad} {platform}: zaten var")
            continue
        video = os.path.join(klasor, "uretim", "video-en.mp4" if platform == "youtube" else "video.mp4")
        if platform == "youtube" and not bolum.get("en"):
            rapor.append(f"{ad} youtube: İngilizce sürüm yok, atlandı")
            continue
        if not os.path.exists(video):
            raise SystemExit(f"{ad} {platform}: video yok")
        if profiller is None:
            r = requests.get(f"{API}/profiles", headers=b, timeout=60); r.raise_for_status()
            profiller = r.json()["data"]
        hesap = hesap_sec(profiller, ayar["yayin"]["profiller"][0], platform)
        if not hesap:
            rapor.append(f"{ad} {platform}: hesap bağlı değil")
            continue
        sayfa = None
        if platform == "facebook":
            r = requests.get(f"{API}/profiles/{hesap}/placements", headers=b, timeout=60); r.raise_for_status()
            s = r.json()["data"]
            if len(s) != 1 and not ayar["dagitim"]["facebook"].get("sayfa"):
                raise SystemExit(f"Facebook: {len(s)} sayfa göründü, ayar.dagitim.facebook.sayfa yazılmalı: {[(x['id'], x['name']) for x in s]}")
            sayfa = ayar["dagitim"]["facebook"].get("sayfa") or s[0]["id"]
        a = alanlar(platform, bolum, sure(video), kapak_adresi(ad), ayar["dagitim"][platform], sayfa) + [("profiles[]", hesap)]
        z = bolum.get("yayin_zamani")
        if not z or datetime.fromisoformat(z) < datetime.now(timezone.utc) + timedelta(minutes=10):
            z = None                                 # saati geçmiş bölüm hemen çıkar
        else:
            a.append(("post[scheduled_at]", z))
        if deneme:
            rapor.append(f"{ad} {platform}: DENEME {json.dumps(a, ensure_ascii=False)}")
            continue
        with open(video, "rb") as f:
            r = requests.post(f"{API}/posts", headers=b, data=a, files=[("media[]", ("video.mp4", f, "video/mp4"))], timeout=900)
        if r.status_code >= 400:
            raise SystemExit(f"{ad} {platform}: Postproxy {r.status_code}: {r.text[:400]}")
        with open(os.path.join(klasor, "dagitim.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"platform": platform, "postproxy": r.json().get("id"), "zaman": z or datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                "kayit": datetime.now(timezone.utc).isoformat(timespec="seconds")}, ensure_ascii=False) + "\n")
        rapor.append(f"{ad} {platform}: takvimde {z or 'hemen'}")
    return rapor or [f"{ad}: açık platform yok"]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("bolum"); ap.add_argument("--deneme", action="store_true"); ap.add_argument("--platform")
    ap.add_argument("--zaman", help="bolum.json'daki saat yerine (ISO, ör. 2027-01-01T16:00:00+03:00)")
    g = ap.parse_args()
    print("\n".join(dagit(g.bolum, g.deneme, g.platform, g.zaman)))
