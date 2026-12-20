"""Plan görsellerini üretir. Yazı üretmez; bütün yazılar kurguda bindirilir.

Sağlayıcılar (ayar.json → gorsel.saglayici):
  gemini  : Google Nano Banana 2.1 (gemini-nano-banana-2.1). GEMINI_GORSEL_API_KEY, yoksa GEMINI_API_KEY.
            2K dikey görsel 0,0504 USD, 1K 0,0336 USD (Gemini API fiyat sayfası, Ekim 2026).
  recraft : Recraft'ın kendi API'si, aracısız. RECRAFT_API_KEY. V4.1 0,035 USD, V4 0,04 USD.
  fal     : fal üzerinden Recraft V4. FAL_KEY. 0,04 USD.

Her plan için birkaç aday üretilir, adaylar denetimden geçer (denetim.py), en iyisi seçilir.
Çağrılar kapıdan (kapi.py) geçer: aynı istem ikinci kez ödenmez, bölüm bütçesi aşılmaz.
Ağ çağrıları ilk kez Actions'ta denenecek; bu ortamdan bu servislere erişim yok.
"""
from __future__ import annotations

import base64
import os
import time

from kapi import Kapi, ozet

STIL = ("Painterly cinematic realism with visible brushwork and rich surface texture. Single warm key light, "
        "3200K, long soft shadows, deep umber shadow areas, restrained palette of cream, gold and umber with one "
        "muted accent. Shallow atmospheric haze for depth: clear foreground, midground and far background layers. "
        "Vertical 9:16 composition, subject in the upper or lower third, a calm low-detail band across the middle "
        "of the frame for captions. 7th century Hejaz setting: mud-brick, palm trunks, woven palm mats, clay, wool.")
YASAK = ("No human faces. No figures seen from the front; at most distant silhouettes from behind. No text, "
         "letters, calligraphy or signage. No domes, minarets, crescents, arches of later Islamic architecture. "
         "No modern objects, glass, metal tools, books with printed pages. No halos or light around figures. "
         "No watermark, signature, logo, inscription or carved writing, and no letter-like marks in haze, sky, "
         "walls or fabric.")

SAGLAYICILAR = {
    #            varsayılan model                   görsel başı USD   anahtar(lar)
    "gemini":  ("gemini-nano-banana-2.1",           0.0504,           ("GEMINI_GORSEL_API_KEY", "GEMINI_API_KEY")),
    "recraft": ("recraftv4_1",                      0.035,            ("RECRAFT_API_KEY",)),
    "fal":     ("fal-ai/recraft/v4/text-to-image",  0.04,             ("FAL_KEY",)),
    # Pollinations: ücretsiz, anahtarsız (deneme). POLLINATIONS_TOKEN varsa hız sınırı gevşer.
    "pollinations": ("flux",                        0.0,              ()),
    # Deneme: Gemini 1K + Real-ESRGAN büyütme (2K'dan ~%33 ucuz)
    "gemini1k": ("gemini-nano-banana-2.1",          0.0336,           ("GEMINI_GORSEL_API_KEY", "GEMINI_API_KEY")),
}


def tam_istem(istem: str) -> str:
    return f"{istem.strip()} {STIL} {YASAK}"


def anahtar(saglayici: str) -> str | None:
    if saglayici == "gemini1k":
        saglayici = "gemini"
    if not SAGLAYICILAR[saglayici][2]:                         # anahtarsız sağlayıcı
        return os.environ.get("POLLINATIONS_TOKEN") or "-"
    return next((os.environ[a] for a in SAGLAYICILAR[saglayici][2] if os.environ.get(a)), None)


def hazir_saglayicilar() -> list[str]:
    return [s for s in SAGLAYICILAR if anahtar(s)]


# ------------------------------------------------------------------ sağlayıcılar
def _gemini(model: str, istem: str, tohum: int, boyut: str = "2K") -> bytes:
    import requests

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    govde = {"contents": [{"parts": [{"text": istem}]}],
             "generationConfig": {"responseModalities": ["IMAGE"], "seed": tohum,
                                  "imageConfig": {"aspectRatio": "9:16", "imageSize": boyut}}}
    r = requests.post(url, params={"key": anahtar("gemini")}, json=govde, timeout=180)
    if r.status_code == 400 and "seed" in r.text:              # tohumu kabul etmeyen sürüm
        govde["generationConfig"].pop("seed")
        r = requests.post(url, params={"key": anahtar("gemini")}, json=govde, timeout=180)
    if r.status_code >= 400:
        raise RuntimeError(f"Gemini {r.status_code}: {r.text[:300]}")
    aday = (r.json().get("candidates") or [{}])[0]
    for p in (aday.get("content") or {}).get("parts") or []:
        veri = p.get("inlineData") or p.get("inline_data")
        if veri and veri.get("data"):
            return base64.b64decode(veri["data"])
    raise RuntimeError(f"Gemini görsel döndürmedi (bitiş nedeni: {aday.get('finishReason')})")


def _recraft(model: str, istem: str, tohum: int) -> bytes:
    import requests

    b = {"Authorization": f"Bearer {anahtar('recraft')}", "Content-Type": "application/json"}
    url = "https://external.api.recraft.ai/v1/images/generations"
    govde = {"prompt": istem[:10000], "model": model, "size": "9:16", "n": 1, "random_seed": tohum,
             "response_format": "b64_json", "image_format": "png"}
    r = requests.post(url, headers=b, json=govde, timeout=180)
    if r.status_code == 400 and "size" in r.text:              # 9:16 desteklenmiyorsa en yakın dikey oran
        govde["size"] = "2:3"
        r = requests.post(url, headers=b, json=govde, timeout=180)
    if r.status_code >= 400:
        raise RuntimeError(f"Recraft {r.status_code}: {r.text[:300]}")
    d = r.json()["data"][0]
    if d.get("b64_json"):
        return base64.b64decode(d["b64_json"])
    g = requests.get(d["url"], timeout=120)                    # adres yaklaşık 24 saat geçerli
    g.raise_for_status()
    return g.content


def _fal(model: str, istem: str, tohum: int) -> bytes:
    import requests

    b = {"Authorization": f"Key {anahtar('fal')}", "Content-Type": "application/json"}
    r = requests.post(f"https://queue.fal.run/{model}", headers=b, timeout=60,
                      json={"prompt": istem, "image_size": "portrait_16_9", "seed": tohum})
    r.raise_for_status()
    is_ = r.json()
    for _ in range(100):
        d = requests.get(is_["status_url"], headers=b, timeout=60).json()
        if d.get("status") == "COMPLETED":
            break
        if d.get("status") in ("FAILED", "ERROR"):
            raise RuntimeError(f"fal işi başarısız: {str(d)[:300]}")
        time.sleep(3)
    else:
        raise RuntimeError("fal işi 5 dakikada bitmedi")
    sonuc = requests.get(is_["response_url"], headers=b, timeout=60).json()
    g = requests.get(sonuc["images"][0]["url"], timeout=120)
    g.raise_for_status()
    return g.content


def _toplu_cevaplar(j: dict) -> list:
    """Batch cevabında 'inlinedResponses' listesini bulur (sürümler arası yol farkı için esnek)."""
    if isinstance(j, dict):
        for k, v in j.items():
            if k in ("inlinedResponses", "inlined_responses"):
                if isinstance(v, list):
                    return v
                if isinstance(v, dict):
                    ic = _toplu_cevaplar(v)
                    if ic:
                        return ic
            else:
                ic = _toplu_cevaplar(v) if isinstance(v, (dict, list)) else []
                if ic:
                    return ic
    elif isinstance(j, list):
        for v in j:
            ic = _toplu_cevaplar(v)
            if ic:
                return ic
    return []


def _gorsel_baytlari(cevap: dict) -> bytes | None:
    for aday in (cevap.get("candidates") or []):
        for p in (aday.get("content") or {}).get("parts") or []:
            veri = p.get("inlineData") or p.get("inline_data")
            if veri and veri.get("data"):
                return base64.b64decode(veri["data"])
    return None


def _gemini_toplu(model: str, ogeler: list[tuple[str, int]], bekleme_dk: int = 300, boyut: str = "2K",
                  aralik: int = 60) -> list[bytes | None]:
    """Gemini Batch API (yarı fiyat). Her öğe (istem, tohum). Sonuç, girdiyle aynı sırada bayt ya da None.
    Hedef süre 24 saat; bekleme_dk dolarsa iş iptal edilir ve eksikler None döner (çağıran normal fiyatla üretir)."""
    import requests

    k = {"x-goog-api-key": anahtar("gemini"), "Content-Type": "application/json"}
    ust = "https://generativelanguage.googleapis.com/v1beta"
    govde = {"batch": {"display_name": f"zaviye-{int(time.time())}",
                       "input_config": {"requests": {"requests": [
                           {"request": {"contents": [{"parts": [{"text": istem}]}],
                                        "generationConfig": {"responseModalities": ["IMAGE"], "seed": tohum,
                                                             "imageConfig": {"aspectRatio": "9:16", "imageSize": boyut}}},
                            "metadata": {"key": f"r{i}"}} for i, (istem, tohum) in enumerate(ogeler)]}}}}
    r = requests.post(f"{ust}/models/{model}:batchGenerateContent", headers=k, json=govde, timeout=120)
    if r.status_code >= 400:
        print(f"[gorsel] toplu iş açılamadı ({r.status_code}): {r.text[:300]}")
        return [None] * len(ogeler)
    ad = r.json().get("name")
    print(f"[gorsel] toplu iş: {ad} · {len(ogeler)} görsel")
    bitis = time.time() + bekleme_dk * 60
    son = {}
    while time.time() < bitis:
        time.sleep(aralik)
        try:
            son = requests.get(f"{ust}/{ad}", headers=k, timeout=60).json()
        except Exception as hata:                     # geçici ağ hatası: bir sonraki turda yeniden
            print("[gorsel] durum okunamadı:", str(hata)[:120])
            continue
        durum = (son.get("metadata") or {}).get("state") or son.get("state") or ""
        if durum.endswith("SUCCEEDED") or (son.get("done") and not son.get("error")):
            break
        if durum.endswith(("FAILED", "CANCELLED", "EXPIRED")) or son.get("error"):
            print(f"[gorsel] toplu iş sonuçsuz: {durum or son.get('error')}")
            return [None] * len(ogeler)
    else:
        try:
            requests.post(f"{ust}/{ad}:cancel", headers=k, timeout=60)
        except Exception:
            pass
        print(f"[gorsel] toplu iş {bekleme_dk} dk içinde bitmedi; iptal edildi, normal üretime dönülüyor")
        return [None] * len(ogeler)
    cevaplar = _toplu_cevaplar(son)
    sonuc: list[bytes | None] = [None] * len(ogeler)
    for i, c in enumerate(cevaplar[:len(ogeler)]):
        ic = c.get("response") or c
        try:
            sonuc[i] = _gorsel_baytlari(ic)
        except Exception:
            sonuc[i] = None
    print(f"[gorsel] toplu iş bitti: {sum(1 for s in sonuc if s)}/{len(ogeler)} görsel geldi")
    return sonuc


def _tam_boy(veri: bytes, hedef=(1080, 1920)) -> bytes:
    """Küçük gelen görseli dikey 1080x1920'ye büyütür (Lanczos); karşılaştırma adil olsun."""
    import io

    from PIL import Image

    im = Image.open(io.BytesIO(veri)).convert("RGB")
    if im.size[1] >= hedef[1]:
        return veri
    if os.environ.get("BUYUTME_MODELI"):                       # Real-ESRGAN (ücretsiz, CPU)
        try:
            import numpy as np
            import torch
            from spandrel import ModelLoader

            global _SR
            if "_SR" not in globals():
                torch.set_num_threads(os.cpu_count() or 2)
                _SR = ModelLoader().load_from_file(os.environ["BUYUTME_MODELI"]).eval()
            t0 = time.time()
            x = torch.from_numpy(np.asarray(im)).permute(2, 0, 1).float().div(255).unsqueeze(0)
            with torch.no_grad():
                y = _SR(x).clamp(0, 1)[0].permute(1, 2, 0).mul(255).byte().numpy()
            im = Image.fromarray(y)
            print(f"[gorsel] Real-ESRGAN ile büyütüldü: {im.size[0]}x{im.size[1]} ({time.time() - t0:.0f} sn)")
        except Exception as hata:                            # büyütücü düşerse Lanczos'a dön
            print("[gorsel] Real-ESRGAN çalışmadı:", str(hata)[:200])
    print(f"[gorsel] pollinations {im.size[0]}x{im.size[1]} verdi; {hedef[0]}x{hedef[1]}'e büyütüldü")
    b = io.BytesIO()
    im.resize(hedef, Image.LANCZOS).save(b, "PNG")
    return b.getvalue()


def _pollinations(model: str, istem: str, tohum: int) -> bytes:
    """Ücretsiz deneme sağlayıcısı. Anonim kullanımda istekler arasında ~15 sn beklenir."""
    import urllib.parse

    import requests

    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(istem[:1800], safe="")
    p = {"model": model, "width": 1080, "height": 1920, "seed": tohum, "nologo": "true", "private": "true"}
    b = {"Authorization": f"Bearer {os.environ['POLLINATIONS_TOKEN']}"} if os.environ.get("POLLINATIONS_TOKEN") else {}
    for deneme in range(4):
        r = requests.get(url, params=p, headers=b, timeout=240)
        if r.status_code == 200 and r.headers.get("content-type", "").startswith("image"):
            time.sleep(16)
            return _tam_boy(r.content)
        time.sleep(20 * (deneme + 1))
    raise RuntimeError(f"Pollinations {r.status_code}: {r.text[:200]}")


def _gemini1k(model: str, istem: str, tohum: int) -> bytes:
    return _tam_boy(_gemini(model, istem, tohum, boyut="1K"))


CAGRILAR = {"gemini": _gemini, "recraft": _recraft, "fal": _fal, "pollinations": _pollinations,
            "gemini1k": _gemini1k}


# ---------------------------------------------------------------------- hat
def ayar_coz(ayar: dict, saglayici: str | None = None) -> tuple[str, str, float]:
    g = ayar["gorsel"]
    s = saglayici or g.get("saglayici", "gemini")
    if s not in SAGLAYICILAR:
        raise ValueError(f"bilinmeyen görsel sağlayıcısı: {s}")
    ozel = (g.get("saglayicilar") or {}).get(s, {})
    return s, ozel.get("model", SAGLAYICILAR[s][0]), float(ozel.get("usd", SAGLAYICILAR[s][1]))


def istekler(bolum: dict, ayar: dict, saglayici: str | None = None,
             planlar: list[int] | None = None) -> list[tuple[int, int, dict]]:
    """Üretilecek her görsel için (plan sırası, aday sırası, önbellek girdisi)."""
    s, model, _ = ayar_coz(ayar, saglayici)
    liste = []
    for i, p in enumerate(bolum["planlar"]):
        if p.get("kart") or not p.get("istem") or (planlar is not None and i not in planlar):
            continue
        istem = tam_istem(p["istem"])                    # tohum istemden türer: aynı istem, aynı görsel
        for a in range(p.get("aday", ayar["gorsel"].get("aday", 2))):
            yeniden = p.get("yeniden", 0)                 # kalite kalınca sahne yeni tohumla üretilir
            liste.append((i, a, {"saglayici": s, "model": model, "istem": istem,
                                 "tohum": int(ozet({"i": istem}), 16) % 90000 + a + 101 * yeniden}))
    return liste


def toplu_mu(ayar: dict, saglayici: str) -> bool:
    return saglayici == "gemini" and bool(ayar["gorsel"].get("toplu"))


def tahmin(bolum: dict, ayar: dict, kapi: Kapi, saglayici: str | None = None) -> tuple[float, int, int]:
    s, _, usd = ayar_coz(ayar, saglayici)
    if toplu_mu(ayar, s):
        usd /= 2                                          # Batch API yarı fiyat
    return kapi.tahmin([("gorsel", girdi, "img", usd) for _, _, girdi in istekler(bolum, ayar, saglayici)])


YEDEK_SAYISI = [0]


def _yedekli(asil, yedek_model: str):
    """Ücretsiz sağlayıcı (Pollinations) başarısız olursa aynı istemi Gemini'ye (normal fiyat) yollar."""
    def cagri(model: str, istem: str, tohum: int) -> bytes:
        try:
            return asil(model, istem, tohum)
        except Exception as hata:
            YEDEK_SAYISI[0] += 1
            print(f"[gorsel] Pollinations düştü ({str(hata)[:120]}); Gemini yedeği kullanıldı (~0,05 USD)")
            return _gemini(yedek_model, istem, tohum)
    return cagri


def uret(bolum: dict, ayar: dict, kapi: Kapi, cagri=None, saglayici: str | None = None,
         planlar: list[int] | None = None) -> dict[int, list[str]]:
    """{plan sırası: [aday dosya yolları]} döner. Aynı istem iki planda geçerse bir kez üretilir."""
    s, _, usd = ayar_coz(ayar, saglayici)
    if cagri is None:
        if not anahtar(s):
            raise RuntimeError(f"{s} görsel anahtarı yok ({' ya da '.join(SAGLAYICILAR[s][2])})")
        cagri = CAGRILAR[s]
        if s == "pollinations" and anahtar("gemini"):
            cagri = _yedekli(cagri, ayar_coz(ayar, "gemini")[1])
    liste = istekler(bolum, ayar, s, planlar)
    hazir: dict[str, bytes] = {}
    if planlar is None and cagri is CAGRILAR.get(s) and toplu_mu(ayar, s):
        eksik, goruldu = [], set()
        for _, _, g in liste:
            o = ozet(g)
            if o not in goruldu and not kapi.var_mi("gorsel", g, "img"):
                goruldu.add(o)
                eksik.append(g)
        if eksik:
            veriler = _gemini_toplu(eksik[0]["model"], [(g["istem"], g["tohum"]) for g in eksik],
                                    int(ayar["gorsel"].get("toplu_bekleme_dk", 300)))
            hazir = {ozet(g): v for g, v in zip(eksik, veriler) if v}
    sonuc: dict[int, list[str]] = {}
    for i, a, girdi in liste:
        o = ozet(girdi)
        fiyat = usd / 2 if o in hazir else usd          # toplu gelen görsel yarı fiyat, eksik kalan normal fiyat
        yol = kapi.cagir("gorsel", girdi, "img", fiyat,
                         (lambda b=hazir[o]: b) if o in hazir else
                         (lambda g=girdi: cagri(g["model"], g["istem"], g["tohum"])))
        sonuc.setdefault(i, []).append(yol)
    return sonuc


if __name__ == "__main__":      # python3 gorsel.py toplu-test : gerçek ağda 2 görsellik toplu deneme (≈0,05 USD)
    import sys

    if sys.argv[1:2] == ["toplu-test"]:
        t0 = time.time()
        v = _gemini_toplu("gemini-nano-banana-2.1",
                          [("A quiet mud-brick courtyard at dawn, palm trunks, warm light. " + STIL, 11),
                           ("An empty woven palm mat on packed earth, soft window light. " + STIL, 12)],
                          bekleme_dk=int(sys.argv[2]) if len(sys.argv) > 2 else 120, aralik=20)
        print("sonuç:", [len(b) if b else None for b in v], f"{time.time() - t0:.0f} sn")
        raise SystemExit(0 if all(v) else 1)
