"""Medine Kral Fehd Mushaf Kurumu'nun genel kullanıma açtığı tilavetler: izin metninin arşiv kaydı ve asıl dosyalar (site Kasım 2026'da yenilendi)."""
import re, requests
H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
def al(u):
    try: r = requests.get(u, headers=H, timeout=90); print("##", u, r.status_code, len(r.text)); return r.text if r.status_code == 200 else ""
    except Exception as e: print("##", u, "HATA", type(e).__name__, str(e)[:150]); return ""
def duz(t): return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.sub(r"<(script|style)[\s\S]*?</\1>", " ", t)))
t = al("https://web.archive.org/web/20261104064619/https://qurancomplex.gov.sa/quran-audios/"); d = duz(t)
for m in re.finditer("حقوق الاستخدام|للاستخدام العام", d): print("İZİN…", d[max(0, m.start() - 250):m.start() + 700])
L = sorted(set(re.findall(r'(?:href|src|data-[a-z-]+)="([^"]+)"', t))); print([x for x in L if re.search(r"sound|audio|recit|hafs|mp3|zip", x, re.I)][:60])
v = al("https://web.archive.org/web/20250219213430/https://qurancomplex.gov.sa/sounds-hafs-muaiqly/"); K = [x for x in sorted(set(re.findall(r'href="([^"]+)"', v))) if re.search(r"download|zip|mp3|rar", x, re.I)]; print(K[:20])
for x in K[:4]:
    u = re.sub(r"^https?://web\.archive\.org/web/\d+[a-z_]*/", "", x if x.startswith("http") else "https://web.archive.org" + x)
    try: r = requests.head(u, headers=H, timeout=40, allow_redirects=True); print("canlı mı:", u, r.status_code, r.headers.get("content-type"), r.headers.get("content-length"))
    except Exception as e: print("canlı mı:", u, type(e).__name__)
for i in ("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv2006",):
    m = requests.get(f"https://archive.org/metadata/{i}", timeout=60).json(); print({k: str(x)[:400] for k, x in m.get("metadata", {}).items() if k in ("title", "description", "licenseurl", "source", "creator", "uploader")}); print([(f["name"], f.get("size"), f.get("format")) for f in m.get("files", []) if "054" in f["name"]])
