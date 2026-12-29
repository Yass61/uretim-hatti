"""Medine Kral Fehd Mushaf Kurumu'nun genel kullanıma açtığı tilavetlerin sayfasını ve ses bağlantılarını listeler."""
import re, requests
H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36", "Accept-Language": "ar,en;q=0.8"}
gor = set()
def al(u):
    try: r = requests.get(u, headers=H, timeout=60); print("##", u, r.status_code, len(r.text)); return r.text
    except Exception as e: print("##", u, "HATA", type(e).__name__, str(e)[:150]); return ""
for u in ("https://qurancomplex.gov.sa/quran-audios/", "https://qurancomplex.gov.sa/en/quran-audios/", "https://qurancomplex.gov.sa/sounds/"):
    t = al(u); i = t.find("حقوق الاستخدام")
    if i > 0: print("LISANS:", re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", t[i:i + 3500]))[:900])
    L = sorted(set(re.findall(r'https?://[^\s"\'<>\\]+', t.replace("\\/", "/"))))
    S = [x for x in L if re.search(r"mp3|audio|recit|sound|quran-aud|zip|tilaw|hafs", x, re.I)]; print(len(L), "bağlantı,", len(S), "ses"); [print("  ", x) for x in S[:45]]; gor |= set(S)
for u in [x for x in gor if not re.search(r"\.(mp3|zip|js|css|png|jpe?g|svg|woff2?)", x) and "qurancomplex" in x][:8]:
    t = al(u); L = sorted(set(re.findall(r'https?://[^\s"\'<>\\]+\.(?:mp3|zip|m4a|ogg)', t.replace("\\/", "/")))); print(len(L), L[:4], L[-2:])
