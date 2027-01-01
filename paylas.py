"""Onaylanan videoyu Zernio (eski adı Late; ayar.yayin.saglayici) ya da Postproxy üzerinden yayınlar (Instagram Reel; ayar.json "yayin" bölümü).

  python3 paylas.py bolumler/<ad>/bolum.json [--deneme]

Yalnız Telegram'dan "video onay" geldiğinde ya da elle "yayinla" aşamasıyla çalışır.
ayar.yayin.taslak = true iken gönderi Postproxy'de TASLAK olarak açılır; panelden bakıp yayınlarsın.
Anahtar: POSTPROXY_API_KEY (GitHub gizli alanı). Video dosyası doğrudan yüklenir (multipart).
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

KOK = os.path.dirname(os.path.abspath(__file__))
API = "https://api.postproxy.dev/api"
ZERNIO = "https://zernio.com/api/v1"


def kart_metni(b: dict) -> str:
    """Kartın gönderi metni: ekrandaki söz/meal ve açıklama düz yazıyla da geçer (arama için), kaynak en altta."""
    ana = b.get("soz") or b.get("hadis") or b.get("meal")
    if not ana:
        return b.get("paylasim_metni") or b["baslik"]
    bas = b.get("giris") or b.get("soyleyen") or b["baslik"]
    par = [bas.rstrip(), f"“{ana.strip().strip('“”')}”", b.get("aciklama") or b.get("not") or b.get("tefekkur") or ""]
    kaynak = b.get("kaynak_ekran") or b.get("kaynak")
    return "\n\n".join(p for p in par + ([f"Kaynak: {kaynak}"] if kaynak else []) if p)


def dizi_duyurusu(gun: str) -> str:
    """ayar.yayin.duyurular içinden, o gün geçerli olan tek satırlık dizi haberi; yoksa boş."""
    try:
        liste = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8"))["yayin"].get("duyurular") or []
    except (OSError, ValueError, KeyError):
        return ""
    return next((d["metin"] for d in liste if d["ilk"] <= gun <= d["son"]), "")


def aciklama(bolum: dict) -> str:
    if bolum.get("tur") == "soz":
        satirlar = [kart_metni(bolum)]
        haber = dizi_duyurusu((bolum.get("yayin_zamani") or datetime.now(timezone.utc).isoformat())[:10])
        if haber:
            satirlar += ["", haber]
    else:
        satirlar = [bolum.get("paylasim_metni") or bolum["baslik"]]
    if bolum.get("alt_baslik"):
        satirlar.append(bolum["alt_baslik"])
    if bolum.get("kaynak_satirlari"):
        satirlar += ["", "Kaynaklar:"] + [f"• {k}" for k in bolum["kaynak_satirlari"]]
    etiketler = bolum.get("etiketler") or seri_etiketleri(bolum.get("seri"))
    if etiketler:
        satirlar += ["", " ".join("#" + e for e in map(temiz_etiket, etiketler[:5]) if e)]   # Instagram: 3-5 ilgili etiket
    return "\n".join(satirlar)[:2200]


def temiz_etiket(e: str) -> str:
    """Instagram etiketi ilk özel karakterde keser: "ihlâs/gizli amel" → "ihlâs", birleşik noktalı "i̇srâ" → "isrâ"."""
    return re.split(r"[^\w]", e.replace("\u0307", "").lstrip("#").strip())[0]


def seri_etiketleri(seri: str | None) -> list[str]:
    """Bölümde etiket yoksa seriye ait etiketler (konular/seriler.json), yoksa ortak etiketler."""
    try:
        s = json.load(open(os.path.join(KOK, "konular", "seriler.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return []
    for anahtar, d in (s.get("seriler") or {}).items():
        if seri and (seri == anahtar or seri == d.get("ad")):
            return d.get("etiketler") or s.get("ortak_etiketler") or []
    return s.get("ortak_etiketler") or []


def yayin_zamani(bolum: dict, yayin: dict) -> str | None:
    """Özel bölüm (örn. kandil öncesi uyarı) kendi saatini taşır; geçmişte kalmışsa olağan slot."""
    ozel = bolum.get("yayin_zamani")
    if ozel:
        try:
            if datetime.fromisoformat(ozel) > datetime.now(timezone.utc) + timedelta(minutes=20):
                return ozel
        except ValueError:
            pass
    if yayin.get("hemen"):                           # Yasin 09.12.2026: onaylanan video sıra beklemeden çıkar
        return hemen_zamani(yayin)
    return sonraki_slot(yayin)                       # Instagram açıklama sınırı


def _dolu_zamanlar() -> list[datetime]:
    dolu = []
    for y in glob.glob(os.path.join(KOK, "bolumler", "*", "yayin.jsonl")):
        for satir in open(y, encoding="utf-8"):
            try:
                k = json.loads(satir)
            except ValueError:
                continue
            if k.get("zaman") and not k.get("iptal"):
                dolu.append(datetime.fromisoformat(k["zaman"]))
    return dolu + _uzak_dolu()


def hemen_zamani(yayin: dict, simdi: datetime | None = None) -> str:
    """Birkaç dakika sonrası; ama başka bir gönderiye "ara_saat"ten (varsayılan 2) yakınsa onun arkasına kayar,
    böylece aynı anda onaylanan videolar üst üste düşmez."""
    tz = ZoneInfo("Europe/Istanbul")
    aday = (simdi or datetime.now(tz)) + timedelta(minutes=5)
    ara = timedelta(hours=float(yayin.get("ara_saat", 2)))
    dolu = sorted(_dolu_zamanlar())
    bas, bit = (int(x) for x in str(yayin.get("saat_araligi", "9-23")).split("-"))
    degisti = True
    while degisti:
        degisti = False
        for d in dolu:
            if abs(aday - d) < ara:
                aday, degisti = d + ara, True
        yerel = aday.astimezone(tz)
        if not bas <= yerel.hour < bit:              # gece yayın yok: sabah ilk saate kayar
            sabah = yerel.replace(hour=bas, minute=0, second=0, microsecond=0)
            aday, degisti = (sabah if yerel.hour < bas else sabah + timedelta(days=1)), True
    return aday.astimezone(tz).replace(second=0, microsecond=0).isoformat()


def _uzak_dolu() -> list[datetime]:
    """Postproxy'de planlı gönderilerin saatleri (anahtar yoksa ya da okunamazsa boş)."""
    if not os.environ.get("POSTPROXY_API_KEY"):
        return []
    try:
        import requests

        r = requests.get(f"{API}/posts", headers={"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"},
                         params={"status": "scheduled", "per_page": 50}, timeout=60)
        return [datetime.fromisoformat(str(g["scheduled_at"]).replace("Z", "+00:00"))
                for g in (r.json().get("data") or []) if g.get("scheduled_at")]
    except Exception as e:
        print("Postproxy takvimi okunamadı:", str(e)[:120])
        return []


def sonraki_slot(yayin: dict, simdi: datetime | None = None) -> str | None:
    """ayar.yayin.takvim ({"gunler":[1,3,5],"saat":"19:00"}; 0=Pazartesi) içinden, daha önce ayrılmış
    en geç slottan sonraki ilk boş zamanı ISO 8601 olarak verir. Takvim yoksa None (hemen/taslak)."""
    t = yayin.get("takvim")
    if not t:
        return None
    tz = ZoneInfo("Europe/Istanbul")
    simdi = simdi or datetime.now(tz)
    dolu = []
    for y in glob.glob(os.path.join(KOK, "bolumler", "*", "yayin.jsonl")):
        for satir in open(y, encoding="utf-8"):
            try:
                k = json.loads(satir)
            except ValueError:
                continue
            if k.get("zaman") and not k.get("iptal"):
                dolu.append(datetime.fromisoformat(k["zaman"]))
    dolu += _uzak_dolu()                          # eşzamanlı onaylar: başka koşunun az önce ayırdığı saat
    en_erken = simdi + timedelta(minutes=30)
    sa, dk = map(int, t.get("saat", "19:00").split(":"))
    for gun in range(0, 60):                      # ilk BOŞ slot: iptal edilen ya da atlanan günler de doldurulur
        aday = (en_erken + timedelta(days=gun)).astimezone(tz).replace(hour=sa, minute=dk, second=0, microsecond=0)
        if aday >= en_erken and aday.weekday() in t["gunler"] and \
                all(abs((aday - d).total_seconds()) > 60 for d in dolu):
            return aday.isoformat()
    return None


def kapak_adresi(ad: str) -> str | None:
    """kapak/<bölüm>.jpg varsa herkese açık adresi (depo açık); yoksa None, Instagram kareyi kendi seçer."""
    if not os.path.exists(os.path.join(KOK, "kapak", ad + ".jpg")):
        return None
    return f"https://raw.githubusercontent.com/Yass61/uretim-hatti/main/kapak/{ad}.jpg"


def kapak_ekle(ad: str) -> None:
    """Takvimde bekleyen gönderinin kapağını ve metnini/etiketlerini günceller; video ve saat değişmez."""
    import requests

    adres = kapak_adresi(ad)
    if not adres:
        raise SystemExit(f"kapak yok: {ad}")
    klasor = os.path.join(KOK, "bolumler", ad)
    bolum = json.load(open(os.path.join(klasor, "bolum.json"), encoding="utf-8"))
    kayit = [json.loads(s) for s in open(os.path.join(klasor, "yayin.jsonl"), encoding="utf-8") if s.strip()]
    pid = next((k["postproxy"] for k in reversed(kayit) if k.get("postproxy") and not k.get("iptal")), None)
    if not pid:
        raise SystemExit(f"takvimde gönderi yok: {ad}")
    b = {"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"}
    once = requests.get(f"{API}/posts/{pid}", headers=b, timeout=60).json()
    r = requests.patch(f"{API}/posts/{pid}", headers=b, timeout=120,
                       json={"post": {"body": aciklama(bolum)}, "platforms": {"instagram": {"cover_url": adres}}})
    if r.status_code >= 400:
        raise SystemExit(f"Postproxy {r.status_code}: {r.text[:400]}")
    son = requests.get(f"{API}/posts/{pid}", headers=b, timeout=60).json()
    if son.get("scheduled_at") != once.get("scheduled_at") or len(son.get("media") or []) != len(once.get("media") or []):
        raise SystemExit(f"DİKKAT: gönderi beklenmedik değişti: {json.dumps(son, ensure_ascii=False)[:600]}")
    print("kapak eklendi:", ad, pid, son.get("scheduled_at"), json.dumps(son.get("platforms"), ensure_ascii=False)[:600])


def form(bolum: dict, yayin: dict, zaman: str | None = None) -> list[tuple[str, str]]:
    alanlar = [("post[body]", aciklama(bolum)), ("platforms[instagram][format]", "reel"),
               ("platforms[instagram][made_with_ai]", "true")]       # Meta: gerçekçi yapay zekâ görüntü/ses etiketi
    alanlar += [("profiles[]", p) for p in yayin.get("profiller") or ["instagram"]]
    if yayin.get("taslak", True):
        alanlar.append(("post[draft]", "true"))
    elif zaman:
        alanlar.append(("post[scheduled_at]", zaman))
    return alanlar


def zernio_paylas(bolum: dict, video: str, yayin: dict, zaman: str | None, klasor: str) -> dict:
    """Zernio (eski adı Late): presign → PUT → POST /posts. Anahtar: ZERNIO_API_KEY ya da (eski ad) POSTPROXY_API_KEY."""
    import requests

    anahtar = os.environ.get("ZERNIO_API_KEY") or os.environ.get("POSTPROXY_API_KEY")
    if not anahtar:
        raise SystemExit("ZERNIO_API_KEY yok")
    b = {"Authorization": f"Bearer {anahtar}"}
    hesap = os.environ.get("ZERNIO_HESAP_ID") or yayin.get("hesap_id")
    if not hesap:                                                    # kullanıcı adından bul
        r = requests.get(f"{ZERNIO}/accounts", headers=b, timeout=60)
        r.raise_for_status()
        liste = r.json().get("accounts", r.json()) if isinstance(r.json(), dict) else r.json()
        ad = (yayin.get("kullanici_adi") or "zaviye.tr").lower()
        bulunan = [a for a in liste if a.get("platform") == "instagram" and
                   ad in json.dumps(a, ensure_ascii=False).lower()] or [a for a in liste if a.get("platform") == "instagram"]
        if len(bulunan) != 1:
            raise SystemExit(f"Instagram hesabı seçilemedi ({len(bulunan)} aday): {[a.get('_id') or a.get('id') for a in bulunan]}")
        hesap = bulunan[0].get("_id") or bulunan[0].get("id")
    boyut = os.path.getsize(video)
    r = requests.post(f"{ZERNIO}/media/presign", headers=b, timeout=60,
                      json={"filename": f"{os.path.basename(klasor)}.mp4", "contentType": "video/mp4", "size": boyut})
    if r.status_code >= 400:
        raise SystemExit(f"Zernio presign {r.status_code}: {r.text[:300]}")
    up = r.json()
    with open(video, "rb") as f:
        r2 = requests.put(up["uploadUrl"], data=f, headers={"Content-Type": "video/mp4"}, timeout=600)
    if r2.status_code >= 400:
        raise SystemExit(f"Yükleme {r2.status_code}")
    govde = {"content": aciklama(bolum), "mediaItems": [{"type": "video", "url": up["publicUrl"]}],
             "platforms": [{"platform": "instagram", "accountId": hesap}]}
    if yayin.get("taslak", True):
        govde["isDraft"] = True
    elif zaman:
        govde.update({"scheduledFor": zaman, "timezone": "Europe/Istanbul"})
    else:
        govde["publishNow"] = True
    r3 = requests.post(f"{ZERNIO}/posts", headers=b, json=govde, timeout=120)
    if r3.status_code >= 400:
        raise SystemExit(f"Zernio {r3.status_code}: {r3.text[:400]}")
    return r3.json()


def karusel_paylas(bolum: dict, bolum_yolu: str, yayin: dict, klasor: str, deneme: bool) -> dict:
    """Kaydırmalı sayfa: sayfalar yeniden çizilir (deterministik), Postproxy'ye media[] olarak yüklenir."""
    import requests
    import karusel

    zaman = yayin_zamani(bolum, yayin)
    alanlar = [("post[body]", aciklama(bolum)), ("platforms[instagram][format]", "post")]
    alanlar += [("profiles[]", x) for x in yayin.get("profiller") or ["instagram"]]
    if yayin.get("taslak", True):
        alanlar.append(("post[draft]", "true"))
    elif zaman:
        alanlar.append(("post[scheduled_at]", zaman))
    if deneme:
        return {"deneme": True, "alanlar": alanlar}
    anahtar = os.environ.get("POSTPROXY_API_KEY")
    if not anahtar:
        raise SystemExit("POSTPROXY_API_KEY yok")
    yollar = karusel.uret(bolum_yolu, os.path.join(klasor, "uretim"))
    acik = [open(y, "rb") for y in yollar]
    try:
        r = requests.post(f"{API}/posts", headers={"Authorization": f"Bearer {anahtar}"}, data=alanlar,
                          files=[("media[]", (os.path.basename(y), f, "image/jpeg")) for y, f in zip(yollar, acik)],
                          timeout=600)
    finally:
        for f in acik:
            f.close()
    if r.status_code >= 400:
        raise SystemExit(f"Postproxy {r.status_code}: {r.text[:400]}")
    sonuc = r.json()
    with open(os.path.join(klasor, "yayin.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"postproxy": sonuc.get("id") or sonuc, "taslak": yayin.get("taslak", True),
                            "zaman": None if yayin.get("taslak", True) else zaman, "tur": "karusel",
                            "kayit": datetime.now(timezone.utc).isoformat(timespec="seconds")}, ensure_ascii=False) + "\n")
    return sonuc


def paylas(bolum_yolu: str, deneme: bool = False) -> dict:
    import requests

    klasor = os.path.dirname(os.path.abspath(bolum_yolu))
    bolum = json.load(open(bolum_yolu, encoding="utf-8"))
    if bolum.get("iptal"):
        raise SystemExit(f"{os.path.basename(klasor)} iptal edildi (yayına alınmaz).")
    if bolum.get("arsiv"):                         # Yasin 20.12.2026: uzun videolara ara; üretilen stokta bekler
        raise SystemExit(f"{os.path.basename(klasor)} arşivde (yayına alınmaz). Yayınlamak için bolum.json'dan 'arsiv' alanını kaldırın.")
    yayin = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8")).get("yayin") or {}
    if bolum.get("tur") == "karusel":
        return karusel_paylas(bolum, bolum_yolu, yayin, klasor, deneme)
    video = os.path.join(klasor, "uretim", "video.mp4")
    if not os.path.exists(video):
        raise SystemExit("video yok: önce üretim gerekli")
    zaman = yayin_zamani(bolum, yayin)
    alanlar = form(bolum, yayin, zaman)
    if kapak_adresi(os.path.basename(klasor)):
        alanlar.append(("platforms[instagram][cover_url]", kapak_adresi(os.path.basename(klasor))))
    if deneme:
        return {"deneme": True, "alanlar": alanlar}
    if yayin.get("saglayici") == "zernio":
        sonuc = zernio_paylas(bolum, video, yayin, zaman, klasor)
        with open(os.path.join(klasor, "yayin.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"zernio": (sonuc.get("post") or sonuc).get("_id") or str(sonuc)[:200],
                                "taslak": yayin.get("taslak", True),
                                "zaman": None if yayin.get("taslak", True) else zaman}, ensure_ascii=False) + "\n")
        return sonuc
    anahtar = os.environ.get("POSTPROXY_API_KEY")
    if not anahtar:
        raise SystemExit("POSTPROXY_API_KEY yok")
    with open(video, "rb") as f:
        r = requests.post(f"{API}/posts", headers={"Authorization": f"Bearer {anahtar}"},
                          data=alanlar, files=[("media[]", ("video.mp4", f, "video/mp4"))], timeout=600)
    if r.status_code >= 400:
        raise SystemExit(f"Postproxy {r.status_code}: {r.text[:400]}")
    sonuc = r.json()
    kayit = os.path.join(klasor, "yayin.jsonl")
    with open(kayit, "a", encoding="utf-8") as f:
        f.write(json.dumps({"postproxy": sonuc.get("id") or sonuc, "taslak": yayin.get("taslak", True),
                            "zaman": None if yayin.get("taslak", True) else zaman,
                            "kayit": datetime.now(timezone.utc).isoformat(timespec="seconds")},
                           ensure_ascii=False) + "\n")
    return sonuc


def ayni_an(a: str | None, b: str | None) -> bool:
    def c(z): return datetime.fromisoformat(str(z).replace("Z", "+00:00"))
    return bool(a and b) and c(a) == c(b)


def metin_guncelle(ad: str, tasi: bool = False) -> None:
    """Takvimde bekleyen gönderilerin (Instagram, Facebook, TikTok) metnini bolum.json'daki güncel haline getirir.
    tasi: saat de bolum.json → yayin_zamani olur (video yeniden yüklenmez) ve kayıtlara yazılır."""
    import requests

    klasor, b = os.path.join(KOK, "bolumler", ad), {"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"}
    bolum = json.load(open(os.path.join(klasor, "bolum.json"), encoding="utf-8"))
    n, yeni, simdi = 0, bolum.get("yayin_zamani"), datetime.now(timezone.utc)
    if tasi and datetime.fromisoformat(yeni) < simdi + timedelta(hours=1):
        raise SystemExit(f"{ad}: yeni saat geçmişte ya da çok yakın: {yeni}")
    for dosya in ("yayin.jsonl", "dagitim.jsonl"):
        yol = os.path.join(klasor, dosya)
        satirlar = [json.loads(s) for s in open(yol, encoding="utf-8") if s.strip()] if os.path.exists(yol) else []
        for k in satirlar:
            if k.get("iptal") or not k.get("postproxy") or not k.get("zaman") or datetime.fromisoformat(k["zaman"]) < simdi:
                continue                                 # yayınlanmışa dokunulmaz
            hedef = yeni if tasi else k["zaman"]
            metin = aciklama({**bolum, "yayin_zamani": hedef})
            u = f"{API}/posts/{k['postproxy']}"
            once = requests.get(u, headers=b, timeout=60).json()
            r = requests.patch(u, headers=b, timeout=120, json={"post": {"body": metin, **({"scheduled_at": yeni} if tasi else {})}})
            if r.status_code >= 400:
                raise SystemExit(f"Postproxy {r.status_code}: {r.text[:400]}")
            son = requests.get(u, headers=b, timeout=60).json()
            if not ayni_an(son.get("scheduled_at"), hedef) or len(son.get("media") or []) != len(once.get("media") or []) or son.get("body") != metin:
                raise SystemExit(f"DİKKAT: gönderi beklenmedik: {json.dumps(son, ensure_ascii=False)[:600]}")
            print("metin güncellendi:", ad, k.get("platform", "instagram"), k["postproxy"], son.get("scheduled_at")); n += 1
            if tasi and not ayni_an(k["zaman"], yeni):   # hemen yaz: yarıda kalırsa kayıt gerçeği göstersin
                k.update(eski_zaman=k["zaman"], zaman=yeni)
                with open(yol, "w", encoding="utf-8") as f:
                    f.write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in satirlar))
    if not n:
        raise SystemExit(f"takvimde gönderi yok: {ad}")


def iptal(bolum_ad: str, post_id: str, dosya: str = "yayin.jsonl") -> None:
    """Takvimdeki bir gönderiyi Postproxy'den siler ve yayin.jsonl'de iptal olarak işaretler (slot boşalır)."""
    import requests

    r = requests.delete(f"{API}/posts/{post_id}", timeout=60,
                        headers={"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"})
    if r.status_code >= 400 and r.status_code != 404:
        raise SystemExit(f"Postproxy silme {r.status_code}: {r.text[:300]}")
    yol = os.path.join(KOK, "bolumler", bolum_ad, dosya)
    satirlar = [json.loads(s) for s in open(yol, encoding="utf-8") if s.strip()]
    for k in satirlar:
        if k.get("postproxy") == post_id:
            k["iptal"] = True
    open(yol, "w", encoding="utf-8").write("".join(json.dumps(k, ensure_ascii=False) + "\n" for k in satirlar))
    print("silindi:", bolum_ad, post_id, r.status_code)


def degistir(ad: str) -> None:
    """Takvimdeki bölümün videosunu değiştirir: eski gönderiler silinir, yenisi aynı ana konur (Instagram, sonra dagit.py)."""
    import dagit

    klasor = os.path.join(KOK, "bolumler", ad)
    video = os.path.join(klasor, "uretim", "video.mp4")
    if not os.path.exists(video) or os.path.getsize(video) < 1_000_000:
        raise SystemExit(f"{ad}: yeni video yok, takvime dokunulmadı")
    an = datetime.now(timezone.utc) + timedelta(hours=1)
    eski = []
    for dosya in ("yayin.jsonl", "dagitim.jsonl"):
        yol = os.path.join(klasor, dosya)
        for k in ([json.loads(x) for x in open(yol, encoding="utf-8") if x.strip()] if os.path.exists(yol) else []):
            if not k.get("iptal"):
                if datetime.fromisoformat(k["zaman"]) < an:
                    raise SystemExit(f"{ad}: yayınlanmış ya da yayına bir saatten az kalmış, dokunulmadı")
                eski.append((k["postproxy"], dosya, k["zaman"]))
    if not eski or len({z for _, _, z in eski}) != 1:
        raise SystemExit(f"{ad}: beklenmeyen takvim {eski}")
    for kimlik, dosya, _ in eski:
        iptal(ad, kimlik, dosya)
    paylas(os.path.join(klasor, "bolum.json"))
    yeni = json.loads(open(os.path.join(klasor, "yayin.jsonl"), encoding="utf-8").readlines()[-1])
    print(ad, "instagram", yeni["postproxy"], yeni["zaman"])
    print("\n".join(dagit.dagit(ad)))
    if yeni["zaman"] != eski[0][2]:
        raise SystemExit(f"{ad}: saat kaydı {eski[0][2]} → {yeni['zaman']}")


def takvim_denetle() -> list[str]:
    """Postproxy'deki takvim ile bolumler/*/yayin.jsonl kayıtlarını karşılaştırır. Sorunları liste olarak döndürür:
    aynı saate iki gönderi, kayıtta olup Postproxy'de olmayan, Postproxy'de olup kayıtta olmayan, başarısız gönderi."""
    import requests

    h = {"Authorization": f"Bearer {os.environ['POSTPROXY_API_KEY']}"}
    sorun, uzak = [], {}
    for durum in ("scheduled", "failed"):
        liste = []
        for sayfa in range(1, 11):                 # öteki hesaplarla birlikte 50'yi aşabilir
            r = requests.get(f"{API}/posts", headers=h, params={"status": durum, "per_page": 50, "page": sayfa}, timeout=60)
            if r.status_code >= 400:
                return [f"Postproxy takvimi okunamadı ({r.status_code})"]
            d = r.json().get("data") or []
            liste += d
            if len(d) < 50:
                break
        for g in liste:
            uzak[g.get("id")] = g
            if durum == "failed" or g.get("status") == "failed":
                sorun.append(f"başarısız gönderi: {g.get('id')}")
    yerel = {}
    for y in glob.glob(os.path.join(KOK, "bolumler", "*", "yayin.jsonl")):
        ad = os.path.basename(os.path.dirname(y))
        for s in open(y, encoding="utf-8"):
            if not s.strip():
                continue
            k = json.loads(s)
            if k.get("iptal") or not k.get("zaman") or not isinstance(k.get("postproxy"), str):
                continue
            if datetime.fromisoformat(k["zaman"]) > datetime.now(timezone.utc):
                yerel[k["postproxy"]] = (ad, k["zaman"])
    for pid, (ad, z) in yerel.items():
        if pid not in uzak:
            sorun.append(f"{ad} ({z[:16]}) kayıtta var, Postproxy takviminde yok")
    ek = {k.get("postproxy") for y in glob.glob(os.path.join(KOK, "bolumler", "*", "dagitim.jsonl"))
          for k in map(json.loads, filter(str.strip, open(y, encoding="utf-8")))}   # öteki hesaplar aynı saatte çıkar
    from hikaye import kayitlar
    ek |= {k.get("postproxy") for k in kayitlar()}                                  # akşam hikâyesi
    saatler = {}
    for pid, g in uzak.items():
        if g.get("status") == "failed" or pid in ek:
            continue
        if pid not in yerel:
            sorun.append(f"Postproxy'de kaydımızda olmayan gönderi: {pid} ({str(g.get('scheduled_at'))[:16]})")
        saatler.setdefault(str(g.get("scheduled_at"))[:16], []).append(pid)
    for saat, ids in saatler.items():
        if len(ids) > 1:
            sorun.append(f"aynı saate {len(ids)} gönderi: {saat} UTC ({', '.join(ids)})")
    return sorun + onayli_ama_takvimsiz()


def onayli_ama_takvimsiz(kok: str = KOK) -> list[str]:
    """Onaylandığı hâlde takvime girmemiş, yayın saati gelecekte olan bölümler (kapi-3, 26.12.2026)."""
    c = []
    for y in glob.glob(os.path.join(kok, "bolumler", "*", "bolum.json")):
        k = os.path.dirname(y)
        z = json.load(open(y, encoding="utf-8")).get("yayin_zamani")
        if not z or datetime.fromisoformat(z) < datetime.now(timezone.utc) or not os.path.exists(k + "/kararlar.jsonl"):
            continue
        son = [json.loads(s) for s in open(k + "/kararlar.jsonl", encoding="utf-8") if s.strip()][-1]
        yayin = [json.loads(s) for s in open(k + "/yayin.jsonl", encoding="utf-8") if s.strip()] if os.path.exists(k + "/yayin.jsonl") else []
        if son.get("karar") == "onay" and not yayin:   # iptal kaydı varsa bilerek kaldırılmıştır
            c.append(f"{os.path.basename(k)}: onaylandı ama takvime girmedi ({z[:16]})")
    return c


if __name__ == "__main__":
    if sys.argv[1] == "denetle":
        sorunlar = takvim_denetle()
        print("\n".join(sorunlar) or "takvim tutarlı")
        if sorunlar and os.environ.get("TELEGRAM_BOT_TOKEN"):
            import telegram
            telegram.mesaj("⚠️ Yayın takvimi uyarısı:\n" + "\n".join("• " + s for s in sorunlar))
        raise SystemExit(0)
    if sys.argv[1] == "kapak":
        kapak_ekle(sys.argv[2])
        raise SystemExit(0)
    if sys.argv[1] in ("metin", "tasi"):
        metin_guncelle(sys.argv[2], tasi=sys.argv[1] == "tasi")
        sys.exit(0)
    if sys.argv[1] == "iptal":
        iptal(sys.argv[2], sys.argv[3])
        raise SystemExit(0)
    if sys.argv[1] == "degistir":
        degistir(sys.argv[2])
        raise SystemExit(0)
    s = paylas(sys.argv[1], "--deneme" in sys.argv)
    print(json.dumps(s, ensure_ascii=False, indent=1)[:1500])
    if "--deneme" not in sys.argv and os.environ.get("TELEGRAM_BOT_TOKEN"):
        import telegram
        b = json.load(open(sys.argv[1], encoding="utf-8"))
        y = json.load(open(os.path.join(KOK, "ayar.json"), encoding="utf-8")).get("yayin") or {}
        ne = "taslak olarak Postproxy'ye yüklendi (panelden yayınla)" if y.get("taslak", True) else \
            "takvime alındı: " + json.loads(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "yayin.jsonl"), encoding="utf-8").readlines()[-1]).get("zaman", "?")[:16].replace("T", " ")
        telegram.mesaj(f"📤 {b['baslik']}: {ne}.")
