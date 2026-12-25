"""Herkese açık YouTube videosunu Gemini'ye bağlantıdan izletir (indirme yok), sabit sorularla çözümler.
  python3 video_coz.py kanal <kanal kimliği>                 → konular/ornek/<ad>/tablo.json (başlık, süre, izlenme)
  python3 video_coz.py coz <klasör> <video kimliği | yerel.mp4> [saniye]
Her video iki kez sorulur: ANLATI (senaryo, ses, teknik) bütününe, SAHNE (çekim çizelgesi) ilk bölümüne, saniyede 2 kareyle.
Sözler aynen dökülmez; yalnız teknik çözümleme tutulur."""
import base64, json, os, re, sys, time, requests
KOK = "https://generativelanguage.googleapis.com/v1beta/models/"
def anahtar(): return os.environ.get("GEMINI_GORSEL_API_KEY") or os.environ["GEMINI_API_KEY"]
GENEL = "Usta bir animasyon yönetmeni ve senaryo doktoru gibi izle. YALNIZ gördüğün ve duyduğun şeye dayan; emin olmadığına null yaz, uydurma. Yanıt Türkçe ve yalnız JSON. Konuşmaları aynen dökme, kendi cümlenle anlat. Zamanları saniye olarak ver.\n"
ANLATI = GENEL + """{"ozet": "2 cümle", "sure_sn": 0,
"kanca": {"ilk_kare": "", "ilk_10sn": "ne görünüyor, ne söyleniyor", "soru": "açılan merak sorusu", "soru_kac_sn": 0, "cevap_kac_sn": 0},
"yapi": [{"bas": 0, "bit": 0, "islev": "kanca/kuruluş/yükselen gerilim/dönüm/doruk/sonuç/ders", "ne_olur": "", "duygu": ""}],
"merak_zinciri": ["her yeni açılan soru ve nerede kapandığı (sn)"],
"anlatim": {"anlatici_payi_yuzde": 0, "diyalog_payi_yuzde": 0, "sessiz_ya_da_yalniz_muzik_yuzde": 0, "konusan_ses_sayisi": 0, "cumle_uzunlugu": "", "zaman_kipi": "", "dil_ozellikleri": ["tekrar, karşıtlık, üç nokta, kısa cümle vb. zamanıyla"], "didaktik_mi": "ders nerede ve nasıl veriliyor"},
"ses": {"anlatici_tonu": "", "muzik": [{"sn": 0, "tur": "", "islev": ""}], "sessizlik_anlari": [], "efektler": ["en etkili 8 efekt, sn"], "kuran_tilaveti": "var mı, nerede, nasıl"},
"gorsel": {"cizim_tarzi": "ayrıntılı", "renk_paleti": "", "isik": "", "arka_plan_ayrintisi": "", "karakter_tasarimi": "", "karakter_tutarliligi": "aynı kişi sahneden sahneye aynı mı, bozulan an (sn)", "kutsal_kisiler_nasil_gosteriliyor": "", "yazi_kullanimi": "altyazı, başlık, kaynak, konum yazıları nasıl"},
"teknik": {"hareket_turu": "tam canlandırma mı, durağan kareye kamera hareketi mi, karışık mı; oranları", "yapay_zeka_izleri": ["bozulan el, yüz, eriyen nesne, tutarsızlık (sn)"], "dudak_senkronu": "", "ortalama_klip_sn": 0, "yontem_tahmini": "nasıl üretilmiş, dayanağıyla"},
"en_guclu_5_sahne": [{"sn": 0, "ne": "", "neden_etkili": ""}], "zayif_5": [{"sn": 0, "ne": ""}], "kapanis": "son 30 sn", "izleten_3_neden": [], "tekrarlanabilir_kurallar": ["bir ekibin bu düzeye çıkması için 10 somut kural"]}"""
SAHNE = GENEL + """Her çekimi (kesmeden kesmeye) sırayla yaz, hiçbirini atlama: {"cekimler": [{"n": 1, "bas": 0.0, "bit": 0.0, "olcek": "çok geniş/geniş/orta/yakın/çok yakın", "aci": "göz/alt/üst/kuş/omuz üstü/öznel", "kamera": "sabit/ileri/geri/kaydırma/dönme/titrek", "hareket": "karede gerçekten ne hareket ediyor; yalnız kamera mı", "icerik": "kısa", "isik": "", "ses": "anlatıcı/diyalog/efekt/müzik/sessiz", "soz_goruntu": "görüntü sözü aynen mi gösteriyor, tamamlıyor mu, karşıt mı", "gecis": "kesme/eritme/karartma/benzer şekil"}], "ritim": "nerede hızlanıyor, nerede duruyor", "tekrar_eden_gorsel_motifler": []}"""
def sor(video, soru, ilk=None, fps=None, model="gemini-flash-latest"):
    p = {"inlineData": {"mimeType": "video/mp4", "data": base64.b64encode(open(video, "rb").read()).decode()}} if os.path.exists(video) else {"fileData": {"fileUri": "https://www.youtube.com/watch?v=" + video, "mimeType": "video/mp4"}}
    m = {**({"startOffset": "0s", "endOffset": f"{ilk}s"} if ilk else {}), **({"fps": fps} if fps else {})}
    if m: p["videoMetadata"] = m
    for d in range(4):
        r = requests.post(KOK + model + ":generateContent", params={"key": anahtar()}, timeout=900, json={"contents": [{"parts": [p, {"text": soru}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1, "maxOutputTokens": 60000}})
        if r.status_code in (429, 500, 503): print("bekleniyor", r.status_code); time.sleep(40 * (d + 1)); continue
        if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:400]}")
        c = r.json(); t = "".join(x.get("text", "") for x in c["candidates"][0]["content"]["parts"]); u = c.get("usageMetadata", {}); print(video, c.get("modelVersion"), u.get("promptTokenCount"), u.get("candidatesTokenCount"), u.get("thoughtsTokenCount"), c["candidates"][0].get("finishReason"))
        t = t[t.index("{"):t.rindex("}") + 1]
        try: return json.loads(t)
        except ValueError:
            try: return json.loads(re.sub(r",(\s*[}\]])", r"\1", t))
            except ValueError: print("bozuk yanıt, yeniden soruluyor")
    raise SystemExit("yanıt alınamadı")
def coz(k, v, ilk=240):
    os.makedirs(k, exist_ok=True); ad = os.path.basename(v).replace(".mp4", "")
    for tur, a in (("anlati", dict(soru=ANLATI)), ("sahne", dict(soru=SAHNE, ilk=ilk, fps=2))):
        y = f"{k}/{ad}.{tur}.json"
        if os.path.exists(y): continue
        try: s = sor(v, **a)
        except (SystemExit, ValueError, KeyError) as h: print("ALINAMADI", ad, tur, str(h)[:300]); continue
        json.dump(s, open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
def kanal(kid, k):
    h = requests.get(f"https://www.youtube.com/channel/{kid}/videos?hl=en", headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en", "Cookie": "SOCS=CAI"}, timeout=60).text; o = {}
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", h)
    def gez(x):
        if isinstance(x, dict):
            l = x.get("lockupViewModel")
            if l and l.get("contentId"): t = re.findall(r'"content": "([^"]+)"', json.dumps(l, ensure_ascii=False)); s = re.findall(r'"text": "(\d+:[\d:]+)"', json.dumps(l)); o[l["contentId"]] = {"baslik": t[0] if t else "", "izlenme": next(iter(re.findall(r"([\d.,]+[KM]?) views", json.dumps(l))), ""), "ne_zaman": next((q for q in t if "ago" in q), ""), "sure": s[0] if s else ""}
            v = x.get("videoRenderer")
            if v: o[v["videoId"]] = {"baslik": v["title"]["runs"][0]["text"], "izlenme": v.get("viewCountText", {}).get("simpleText", ""), "ne_zaman": v.get("publishedTimeText", {}).get("simpleText", ""), "sure": v.get("lengthText", {}).get("simpleText", "")}
            [gez(q) for q in x.values()]
        elif isinstance(x, list): [gez(q) for q in x]
    if m: gez(json.loads(m.group(1)))
    if not o:
        r = requests.get(f"https://www.youtube.com/feeds/videos.xml?channel_id={kid}", timeout=60).text
        for e in r.split("<entry>")[1:]: o[re.search(r"<yt:videoId>(.*?)<", e).group(1)] = {"baslik": re.search(r"<title>(.*?)<", e).group(1), "izlenme": re.search(r'views="(\d+)"', e).group(1), "ne_zaman": re.search(r"<published>(.*?)<", e).group(1)}
    os.makedirs(k, exist_ok=True); json.dump(o, open(f"{k}/tablo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(len(o), "video")
if __name__ == "__main__":
    if sys.argv[1] == "kanal": kanal(sys.argv[2], sys.argv[3])
    else: [coz(sys.argv[2], v) for v in sys.argv[3:]]
