"""Medine Kral Fehd Mushaf Kurumu'nun kendi ses dosyaları: arşivlenmiş sayfalardaki adresler ve hâlâ açılıp açılmadıkları."""
import re, time, requests
H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
def al(u, n=3):
    for i in range(n):
        try:
            r = requests.get(u, headers=H, timeout=120)
            if r.status_code == 200: return r.text
            print("##", u[:140], r.status_code)
        except Exception as e: print("##", u[:140], type(e).__name__)
        time.sleep(12)
    return ""
B = set()
for ad in ("muaiqly", "huthify", "ayyoub", "muhanna", "akhdar"):
    t = al(f"https://web.archive.org/web/20261104064619/https://qurancomplex.gov.sa/quran-audio-hafs-{ad}/").replace("\\/", "/")
    x = set(re.findall(r'https?://[^\s"\'<>&]+?\.(?:mp3|zip|rar)', t)); z = [m for m in re.findall(r'href="([^"]+)"', t) if re.search("download|dl|zip|ayat|drive", m, re.I)][:12]
    print(ad, len(t), sorted(x)[:6], len(x), z, re.findall(r"audioigniter[^\"'\s]{0,80}playlist[^\"'\s]{0,60}", t)[:4], re.findall(r'data-tracks-url="([^"]+)"', t)[:3]); B |= set(sorted(x)[:3]); time.sleep(5)
for s in ("qurancomplex.gov.sa/*&filter=mimetype:audio.*", "qurancomplex.gov.sa/*&filter=original:.*(mp3|zip).*"):
    print(s, al(f"https://web.archive.org/cdx/search/cdx?url={s}&matchType=domain&collapse=urlkey&limit=60&fl=original,timestamp,statuscode,length", 2)[:5000])
for u in sorted(B):
    u = re.sub(r"^https?://web\.archive\.org/web/\w+/", "", u)
    try: r = requests.get(u, headers=H, timeout=40, stream=True); print("canlı:", u, r.status_code, r.headers.get("content-type"), r.headers.get("content-length"))
    except Exception as e: print("canlı:", u, type(e).__name__)
