"""Medine Kral Fehd Mushaf Kurumu'nun genel kullanıma ücretsiz açtığı tilavetlerden âyet alır (izin: konular/TILAVET_IZNI.md).

  python3 kurum_tilavet.py ornek 54:45            -> her okuyucudan âyeti alır, Telegram'a yollar
  python3 kurum_tilavet.py al muaykili 54:45,3:123 -> ses/tilavet/<okuyucu>/SSSAAA.mp3

Paketler 0,8-1,3 GB; yalnız istenen âyetin baytları okunur (HTTP Range). Kurumun sunucusu kapalıysa aynı dosyanın arşiv kaydı kullanılır.
"""
from __future__ import annotations

import io
import os
import re
import sys
import time
import zipfile

import requests

H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
K = "https://download.qurancomplex.gov.sa/new-sounds/"
OKUYUCULAR = {   # ad, kurumun adresi, arşiv kaydının tarihi
    "muaykili": ("Mâhir el-Muaykılî", K + "muaiqly-08/hafs%5Cayat-12-1-2020.zip", "20250508075504"),
    "muhenna": ("Hâlid el-Mühennâ", K + "muhanna/hafs/muhanna-ayat.zip", "20220418163705"),
    "ahdar": ("İbrâhim el-Ahdar", K + "akhdar/hafs/akhdar-ayat.zip", "20220417170919"),
}


class Uzak(io.RawIOBase):
    """Uzaktaki dosyayı parça parça okur."""

    def __init__(self, url: str):
        self.url, self.yer, self.s = url, 0, requests.Session()
        r = self._al(0, 0)
        m = re.search(r"/(\d+)$", r.headers.get("content-range", ""))
        if r.status_code != 206 or not m: raise RuntimeError(f"parça okuma yok ({r.status_code})")
        self.boy = int(m.group(1))

    def _al(self, a: int, b: int):
        for i in range(4):
            try:
                r = self.s.get(self.url, headers={**H, "Range": f"bytes={a}-{b}"}, timeout=90, stream=True)
                if r.status_code in (200, 206, 403, 404): return r
            except requests.RequestException as h:
                if i == 3: raise
            time.sleep(8)
        raise RuntimeError("sunucu yanıt vermedi")

    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.yer
    def seek(self, n, nasil=0): self.yer = n + (0, self.yer, self.boy)[nasil]; return self.yer

    def readinto(self, b):
        n = min(len(b), self.boy - self.yer)
        if n <= 0: return 0
        v = self._al(self.yer, self.yer + n - 1).content
        b[:len(v)] = v; self.yer += len(v); return len(v)


def ac(kod: str) -> zipfile.ZipFile:
    _, url, tarih = OKUYUCULAR[kod]; hata = []
    for u in (url, f"https://web.archive.org/web/{tarih}id_/{url}"):
        try: z = zipfile.ZipFile(io.BufferedReader(Uzak(u), 1 << 20)); print(kod, "kaynak:", u.split("/")[2], len(z.namelist()), "dosya"); return z
        except Exception as h: hata.append(f"{u.split('/')[2]}: {type(h).__name__} {str(h)[:90]}")
    raise RuntimeError(f"{kod}: " + " | ".join(hata))


def bul(z: zipfile.ZipFile, sure: int, ayet: int) -> str:
    A = [n for n in z.namelist() if n.lower().endswith((".mp3", ".wav"))]
    for d in (rf"(?<!\d){sure:03d}{ayet:03d}(?!\d)", rf"(?<!\d){sure:03d}\D{{1,3}}{ayet:03d}(?!\d)"):
        b = [n for n in A if re.search(d, n.rsplit("/", 1)[-1])]
        if len(b) == 1: return b[0]
    raise KeyError(f"{sure}:{ayet} adı tek değil; örnek adlar: {A[:4]} … {A[-2:]}")


def al(kod: str, ayetler: list[tuple[int, int]], kok: str = "ses/tilavet") -> list[str]:
    z, cik = ac(kod), []
    for s, a in ayetler:
        ad = bul(z, s, a); v = z.read(ad); y = os.path.join(kok, kod, f"{s:03d}{a:03d}.mp3"); os.makedirs(os.path.dirname(y), exist_ok=True)
        open(y, "wb").write(v); cik.append(y); print(y, len(v), "<-", ad)
    return cik


def liste() -> None:
    """Kurumun ses klasöründeki bütün paketleri arşiv dizininden yazar (yeni okuyucu eklemek için)."""
    for kok in ("download.qurancomplex.gov.sa/new-sounds/", "download.qurancomplex.gov.sa/sounds/", "download.qurancomplex.gov.sa/"):
        for i in range(4):
            try:
                r = requests.get("https://web.archive.org/cdx/search/cdx", params={"url": kok + "*", "fl": "timestamp,original,statuscode,length", "collapse": "urlkey", "limit": "4000", "filter": "original:.*(zip|ayat|ayah).*"}, headers=H, timeout=120)
                print("##", kok, r.status_code); print(r.text[:14000]); break
            except requests.RequestException as h: print(kok, h); time.sleep(10)


if __name__ == "__main__":
    if sys.argv[1] == "liste":
        liste(); sys.exit()
    A = [tuple(int(x) for x in p.split(":")) for p in sys.argv[-1].split(",")]
    if sys.argv[1] == "al": al(sys.argv[2], A)
    else:
        import telegram
        n = 0
        for kod, (ad, _, _) in OKUYUCULAR.items():
            try:
                for y in al(kod, A): telegram.ses(y, f"{ad} · {A[0][0]}:{A[0][1]}"); n += 1
            except Exception as h: print("HATA", kod, h)
        if not n: sys.exit(1)
