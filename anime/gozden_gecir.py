"""Bölümü ikinci göze (Gemini) denetletir: çizimden önce metin + sahne planı, Yasin görmeden önce bitmiş video.
  python3 anime/gozden_gecir.py konular/denetim/<bölüm>.md [video.mp4]
  python3 anime/gozden_gecir.py sesler anime/<liste>-ses.json <klasör>   → her sesi yazıya döker, metinle karşılaştırır (30.12.2026: ses okuma talimatını da okuyabiliyor)
Sonuç yalnız günlüğe yazılır; uyarılar süzülür, kaynakla çelişen ya da kurala uymayan öneri uygulanmaz (konular/TARZ.md §7)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from video_coz import sor
KURAL = """Kısa dikey siyer dizisi. Değişmez kurallar (bunlara aykırı öneri verme): yüz gösterilmez; peygamber ve melek çizilmez; Allah Resûlü'nün (s.a.v.) sözü ya da işi anlatılırken karede tek kişi bulunmaz; kan yok; tek anlatıcı var, ayrı karakter sesi yok; kaynakta olmayan söz, duygu, bakış, hareket eklenmez; yapay soru ve ders cümlesi yok; bölüm merakla biter. """
METIN = KURAL + """Kaynağı görmemiş, konuyu hiç bilmeyen bir izleyici ve usta bir kurgu yönetmeni gibi oku. Türkçe, kısa, yalnız JSON:
{"anlasilan": "olay 2 cümleyle", "takildigim_yer": ["izleyicinin anlamayacağı ya da yanlış anlayacağı söz"], "soz_goruntu_uyumsuz": ["hangi sahne, neden"], "sahneler_arasi_kopukluk": [], "yanlis_okunabilir_kelime": [], "gereksiz": [], "en_onemli_3_duzeltme": ["somut"], "puan_10": 0}"""
VIDEO = KURAL + """Bu bölümün bitmiş videosu; altında onaylı metni ve sahne planı var. Kare kare dikkatle izle ve dinle. YALNIZ gördüğün hatayı saniyesiyle yaz, emin değilsen yazma. Türkçe, yalnız JSON:
{"goruntu_hatasi": [{"sn": 0, "ne": "beliren/kaybolan nesne, bozuk el, yüz görünmesi, kopuk hareket"}], "ses_hatasi": [{"sn": 0, "ne": "yanlış okunan kelime, tık, çok kısık/yüksek, yutulan söz"}], "altyazi_hatasi": [{"sn": 0, "ne": ""}], "kural_ihlali": [{"sn": 0, "ne": ""}], "tempo": [{"sn": 0, "ne": "çok hızlı/çok uzun"}], "son_sahne_okunabiliyor_mu": "", "en_onemli_3_duzeltme": [], "puan_10": 0}"""
def sesler(liste, k):
    import base64, difflib, re, requests; from okunus import okunus; from video_coz import KOK, anahtar
    d = lambda s: re.sub(r"[^a-zçğıöşü ]", "", s.replace("İ", "i").replace("I", "ı").lower().translate(str.maketrans("âîû", "aiu")).replace("-", " ")).split(); kotu = 0
    for ad, m in json.load(open(liste, encoding="utf-8"))["soz"].items():
        metin = okunus(m if isinstance(m, str) else m["metin"])
        r = requests.post(KOK + "gemini-flash-latest:generateContent", params={"key": anahtar()}, timeout=180, json={"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(f"{k}/{ad}.mp3", "rb").read()).decode()}}, {"text": "Bu ses kaydında duyulan HER kelimeyi Türkçe olarak aynen yaz; hiçbir şey ekleme, düzeltme, atlama. Bir kelime ortasından bölünerek ya da duraklayarak okunuyorsa bölündüğü yere | koy (ör. kur|a). Yalnız döküm."}]}], "generationConfig": {"temperature": 0}})
        s = r.json()["candidates"][0]["content"]["parts"][-1]["text"].strip() if r.ok else f"HATA {r.status_code}"
        o = difflib.SequenceMatcher(None, "".join(d(metin)), "".join(d(s))).ratio(); kotu += o < .93; print("BAK " if o < .93 else "iyi ", ad, round(o, 2), "|", s, flush=True)
    print("bakılacak:", kotu)
if __name__ == "__main__":
    if sys.argv[1] == "sesler": sesler(*sys.argv[2:]); sys.exit()
    m = open(sys.argv[1], encoding="utf-8").read()
    if len(sys.argv) > 2: s = sor(sys.argv[2], VIDEO + "\n\n" + m, fps=4)
    else:
        import requests; from video_coz import KOK, anahtar
        r = requests.post(KOK + "gemini-flash-latest:generateContent", params={"key": anahtar()}, timeout=300, json={"contents": [{"parts": [{"text": METIN + "\n\n" + m}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}})
        if not r.ok: sys.exit(f"{r.status_code} {r.text[:300]}")
        t = r.json()["candidates"][0]["content"]["parts"][-1]["text"]
        try: s = json.loads(t)
        except ValueError: s = t
    print(json.dumps(s, ensure_ascii=False, indent=1))
