"""EveryAyah'taki âyet kesimleri, Medine Kral Fehd Mushaf Kurumu'nun genel kullanıma açtığı kayıtla aynı mı? Dalga karşılaştırması."""
import json, subprocess, requests, numpy as np
from tilavet import indir
H = {"User-Agent": "Mozilla/5.0"}
def pcm(y): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", y, "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
def benzer(kisa, uzun):
    k = kisa - kisa.mean(); n = 1 << int(np.ceil(np.log2(len(k) + len(uzun))))
    c = np.fft.irfft(np.fft.rfft(uzun, n) * np.conj(np.fft.rfft(k, n)), n)[:len(uzun) - len(k)]
    e = np.concatenate([[0], np.cumsum(uzun.astype(float) ** 2)]); e = e[len(k):len(k) + len(c)] - e[:len(c)]
    r = c / np.sqrt(np.maximum(e, 1e-6) * (k ** 2).sum()); i = int(np.abs(r).argmax()); return round(float(abs(r[i])), 3), round(i / 8000, 2)
def al(u, y): open(y, "wb").write(requests.get(u, headers=H, timeout=180).content); return y
U = pcm(al("https://archive.org/download/vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv2006/054.mp3", "u.mp3")); print("kurum sûresi sn", len(U) / 8000)
for ok in ("MaherAlMuaiqly128kbps", "Ghamadi_40kbps", "Hudhaify_128kbps"):
    for a in (17, 45, 46):
        try: k = pcm(indir(ok, 54, a, "k.mp3")); print(ok, a, round(len(k) / 8000, 2), "sn; örtüşme, yer:", benzer(k[1600:-1600], U))
        except Exception as h: print(ok, a, "HATA", h)
r = requests.get("https://api.github.com/repos/MashhorSoftware/quran-hifz-models/releases/tags/reciters1", timeout=60); print(r.status_code)
if r.ok: j = r.json(); print((j.get("body") or "")[:1500]); print([(a["name"], a["size"]) for a in j["assets"]][:40])
for q in ("مجمع الملك فهد الحذيفي", "مجمع الملك فهد محمد أيوب", "مجمع الملك فهد خالد المهنا", "مجمع الملك فهد إبراهيم الأخضر"):
    d = requests.get("https://archive.org/advancedsearch.php", params={"q": f"({q}) AND mediatype:audio", "fl[]": ["identifier", "title"], "rows": 8, "output": "json", "sort[]": "downloads desc"}, headers=H, timeout=60)
    try: print(q, [(x["identifier"], str(x.get("title"))[:90]) for x in d.json()["response"]["docs"]])
    except Exception as h: print(q, "HATA", d.status_code)
