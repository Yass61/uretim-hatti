"""Tarz denetimi: bir bölümün film.json'u konular/TARZ.md kalıbına uyuyor mu? Çizimden ÖNCE koşulur.
Sayılar onaylanan 14 Kapı bölümünün ölçümünden (28.12.2026). python anime/tarz.py <film.json> ..."""
import json, re, sys

YASAK = ["Mekke'nin büyükleri", "Mekke’nin büyükleri", "Peki ne oldu", "biliyor muydunuz", "İşte o an"]


def denetle(F, kapi=False):
    C, h = F["cekimler"], []
    T = sum(c["sure"] for c in C)
    soz = [s["metin"] for c in C for s in c.get("soz", [])]
    kart = [i for i, c in enumerate(C) if c.get("baslik")]
    if len(kart) != 1:
        h.append(f"bölüm kartı 1 olmalı, {len(kart)} var")
    else:
        b = sum(c["sure"] for c in C[:kart[0]])
        if not 3 <= b <= 9: h.append(f"soğuk açılış 3-9 sn olmalı, {b:.1f} sn")
        if not any(c.get("soz") for c in C[:kart[0]]): h.append("soğuk açılışta söz yok")
    if not 55 <= T <= 150: h.append(f"süre 55-150 sn olmalı, {T:.0f} sn")
    if T / len(C) < 4: h.append(f"çekim ortalaması en az 4 sn, {T/len(C):.1f} sn (koşuşturma)")
    hiz = sum(len(m.split()) for m in soz) / T
    if hiz > 1.6: h.append(f"söz yoğunluğu en çok 1,6 kelime/sn, {hiz:.2f}")
    for m in soz:
        for c_ in re.split(r"(?<=[.!?:…”])\s+", m):
            if len(c_.split()) > 12: h.append(f"cümle 12 kelimeyi aşıyor: {c_}")
        for y in YASAK:
            if y.lower() in m.lower(): h.append(f"yasak söz «{y}»: {m}")
    ay = [i for i, c in enumerate(C) if c.get("ayet") or c.get("tilavet")]
    if len(ay) > 1: h.append("tilavet bir kez olur")
    if ay:
        i = ay[0]; bas = sum(c["sure"] for c in C[:i]) / T
        if bas < .45: h.append(f"tilavet hikâyenin ortasında (%{bas*100:.0f}); olay tamamlanınca gelir")
        if C[i].get("soz"): h.append("tilavetin üstünde anlatıcı var")
        if not kapi and not any(s["metin"].rstrip().endswith(":") for s in C[i-1].get("soz", [])[-1:]):
            h.append("tilavetten önce hazırlayan cümle yok (son cümle «:» ile biter)")
        if i == len(C) - 1: h.append("tilavetten sonra kapanış cümlesi yok")
    if not kapi:
        if not C[-1].get("soz"): h.append("son çekimde merak cümlesi yok")
        elif C[-1]["soz"][-1]["metin"].rstrip("”").endswith("?"): h.append("merak soruyla değil olayla kurulur")
        for c in C:
            k = c.get("kamera")
            if isinstance(k, list) and len(k) > 2: h.append(f"{c.get('ad')}: kamera tek hareket olmalı, {len(k)} nokta (titreme)")
    return h


if __name__ == "__main__":
    kotu = 0
    for p in sys.argv[1:]:
        h = denetle(json.load(open(p, encoding="utf-8")), "kapi-" in p); kotu += bool(h)
        print(p, "TAMAM" if not h else "UYMUYOR\n  - " + "\n  - ".join(h))
    sys.exit(bool(kotu))
