"""Medine Kral Fehd Mushaf Kurumu'nun genel kullanıma açtığı tilavetleri arar (site 2026'da yenilendi)."""
import re, requests
H = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36", "Accept-Language": "ar,en;q=0.8"}
def al(u):
    try: r = requests.get(u, headers=H, timeout=60); print("##", u, r.status_code, len(r.text), r.url); return r.text if r.status_code == 200 else ""
    except Exception as e: print("##", u, "HATA", type(e).__name__, str(e)[:150]); return ""
def duz(t): return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", re.sub(r"<(script|style)[\s\S]*?</\1>", " ", t)))
t = al("https://qurancomplex.gov.sa/quran-developer-platform"); print(duz(t)[:5000])
for m in re.finditer(r"صوت|تلاو|audio|recit", t): print("  …", re.sub(r"\s+", " ", t[max(0, m.start() - 90):m.start() + 160]).replace("\n", " ")) if m.start() % 7 == 0 else None
print([x for x in sorted(set(re.findall(r'https?://[^\s"\'<>\\]+', t.replace("\\/", "/")))) if "w3.org" not in x])
print(sorted(set(re.findall(r'"(/[a-z][^"\s]{2,90})"', t.replace("\\", ""))))[:80])
a = al("https://qurancomplex.gov.sa/"); [print("  ana…", re.sub(r"\s+", " ", duz(a)[max(0, m.start() - 100):m.start() + 200])) for m in list(re.finditer("تلاوات|الصوتية", duz(a)))[:6]]
for u in ("https://archive.org/wayback/available?url=qurancomplex.gov.sa/quran-audios/", "https://archive.org/wayback/available?url=qurancomplex.gov.sa/sounds-hafs-muaiqly/"): print(al(u)[:400])
w = al("https://web.archive.org/web/2026/https://qurancomplex.gov.sa/quran-audios/"); i = w.find("حقوق الاستخدام"); print("LİSANS:", duz(w[i:i + 6000])[:1200] if i > 0 else "yok"); print(sorted(set(re.findall(r'https?://[^\s"\'<>\\]+\.(?:mp3|zip)', w)))[:20], [x for x in sorted(set(re.findall(r'href="([^"]+)"', w))) if re.search("sound|audio|recit|hafs", x)][:30])
