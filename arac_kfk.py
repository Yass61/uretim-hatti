"""Medine Kral Fehd Mushaf Kurumu'nun resmî ses sunucusu: hangi okuyucular, hangi klasörler, hâlâ açık mı."""
import re, time, collections, requests
H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}
def al(u, n=6):
    for i in range(n):
        try:
            r = requests.get(u, headers=H, timeout=120)
            if r.status_code == 200: return r.text
            print("##", r.status_code)
        except Exception as e: print("##", type(e).__name__)
        time.sleep(15)
    return ""
C = "https://web.archive.org/cdx/search/cdx?url=%s&matchType=host&collapse=urlkey&limit=40000&fl=original,timestamp,statuscode,length"
for h in ("audio.qurancomplex.gov.sa", "download.qurancomplex.gov.sa"):
    S = [x.split() for x in al(C % h).splitlines()]; K = collections.defaultdict(list)
    for s in S:
        if len(s) > 2 and re.search(r"\.(mp3|zip|rar)(\?|$)", s[0], re.I): K[s[0].rsplit("/", 1)[0]].append((s[0].rsplit("/", 1)[1], s[1], s[2], s[-1]))
    print(h, len(S)); [print(k, len(v), v[:2], v[-1]) for k, v in sorted(K.items())]
for u in ("https://audio.qurancomplex.gov.sa/", "https://audio.qurancomplex.gov.sa/site/library/quran/alakhdar/054.mp3", "https://audio.qurancomplex.gov.sa/site/library/quran/almuaiqly/054.mp3"):
    try: r = requests.get(u, headers=H, timeout=40, stream=True); print("canlı:", u, r.status_code, r.headers.get("content-type"), r.headers.get("content-length"))
    except Exception as e: print("canlı:", u, type(e).__name__)
