"""Herkese açık YouTube videosunu Gemini'ye bağlantıdan izletir (indirme yok), sabit sorularla çözümler.
  python3 video_coz.py kanal <kanal kimliği>                 → konular/ornek/<ad>/tablo.json (başlık, süre, izlenme)
  python3 video_coz.py coz <klasör> <video kimliği | yerel.mp4> [saniye]
Her video üç kez sorulur: ANLATI (ses, teknik) ve SENARYO (sahne sahne kurgu, iddialar) bütününe, SAHNE (çekim çizelgesi) ilk bölümüne, saniyede 2 kareyle.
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
SENARYO = GENEL + """Bu bir siyer bölümü. Senaryoyu bir senarist gibi sök: {"tek_cumle": "bölüm ne hakkında", "bas_kisi_ve_istegi": "", "engel": "", "acilis": {"ilk_soz_kimin": "anlatıcı/kişi", "ilk_15sn": "", "zaman": "olayın neresinden başlıyor (baştan/ortadan)"}, "sahneler": [{"bas": 0, "bit": 0, "yer": "", "kisiler": "", "ne_olur": "", "ne_degisti": "sahne sonunda ne değişti", "anlatici_mi_diyalog_mu": "", "gerilim_1_10": 0, "sonraki_sahneye_bag": ""}], "tarihi_iddialar": [{"sn": 0, "iddia": "tarih, sayı, isim, olay, rüya, diyalogdaki bilgi", "kaynak_soyleniyor_mu": ""}], "uydurma_gorunen_diyalog_ve_ayrinti": [{"sn": 0, "ne": ""}], "kaynak_gosterimi": "", "onceki_sonraki_bolume_bag": "", "ders_nasil_veriliyor": "", "son_30sn": "", "gereksiz_uzayan_yerler": [], "en_iyi_3_senaryo_hamlesi": [], "zayif_3_nokta": []}"""
def sor(video, soru, ilk=None, fps=None, model="gemini-flash-latest", bas=0, ek=None, dusuk=False):
    p = {"inlineData": {"mimeType": "audio/mp3" if video.endswith(".mp3") else "video/mp4", "data": base64.b64encode(open(video, "rb").read()).decode()}} if os.path.exists(video) else {"fileData": {"fileUri": "https://www.youtube.com/watch?v=" + video, "mimeType": "video/mp4"}}
    m = {**({"startOffset": f"{bas}s", "endOffset": f"{ilk}s"} if ilk else {}), **({"fps": fps} if fps else {})}
    if m: p["videoMetadata"] = m
    for d in range(4):
        r = requests.post(KOK + model + ":generateContent", params={"key": anahtar()}, timeout=900, json={"contents": [{"parts": [p, *([{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(ek, "rb").read()).decode()}}] if ek and os.path.exists(ek) else [{"fileData": {"fileUri": "https://www.youtube.com/watch?v=" + ek.rsplit(":", 2)[0], "mimeType": "video/mp4"}, "videoMetadata": {"startOffset": ek.rsplit(":", 2)[1] + "s", "endOffset": ek.rsplit(":", 2)[2] + "s", "fps": .5}}] if ek else []), {"text": soru}]}], "generationConfig": {**({"mediaResolution": "MEDIA_RESOLUTION_LOW"} if dusuk else {}), "responseMimeType": "application/json", "temperature": 0.1, "maxOutputTokens": 60000}})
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
    for tur, a in (("anlati", dict(soru=ANLATI)), ("senaryo", dict(soru=SENARYO)), ("sahne", dict(soru=SAHNE, ilk=ilk, fps=2))):
        y = f"{k}/{ad}.{tur}.json"
        if os.path.exists(y): continue
        try: s = sor(v, **a)
        except (SystemExit, ValueError, KeyError) as h: print("ALINAMADI", ad, tur, str(h)[:300]); continue
        json.dump(s, open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
SES = GENEL + """Yalnız ANLATICI SESİNE odaklan, dikkatle dinle: {"dil": "", "cinsiyet": "", "algilanan_yas": "", "kalinlik": "çok kalın/kalın/orta/ince", "sicaklik_10": 0, "dramatiklik_10": 0, "yakinlik_10": "kulağa fısıldar gibi 10, salona seslenir gibi 1", "benzetme": "dede masalı, belgesel, fragman, haber, vaiz, arkadaş sohbeti vb.", "hiz": "yavaş/orta/hızlı", "ilk_60sn_kelime_sayisi": 0, "duraklama": "nerede, ne kadar", "yapay_zeka_mi": "evet/hayır/emin değilim, neden", "ayri_karakter_sesi": "var mı", "konusma_nasil_okunuyor": "kişilerin sözlerini anlatıcı nasıl okuyor", "muzik_sese_gore": "", "izleyiciyi_tutan": "", "yoran": ""}"""
def ses(k, v):
    """Rakiplerin anlatıcı sesi (01.01.2027, Yasin: «kullananlar ne yapıyor»)."""
    os.makedirs(k, exist_ok=True); y = f"{k}/{os.path.splitext(os.path.basename(v))[0]}.ses.json"
    if not os.path.exists(y): json.dump(sor(v, SES, ilk=None if os.path.exists(v) else 180), open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ROL = {"u": "Ümeyye: yaşlı, iri, ağır başlı Mekkeli kabile reisi; korkuyor ama gururu ağır basıyor", "c": "Ebû Cehil: zayıf, keskin dilli, iğneleyerek kışkırtan Mekkeli lider", "k": "Ümeyye'nin karısı: olgun kadın, kocası için endişeli, uyarıyor"}
def karakter(k, v):
    """Dizi karakter sesi seçmesi: kayıt role ne kadar uyuyor (01.01.2027)."""
    os.makedirs(k, exist_ok=True); ad = os.path.splitext(os.path.basename(v))[0]; y = f"{k}/{ad}.karakter.json"
    if os.path.exists(y): return
    soru = GENEL + "Bu bir Türkçe animasyon dizisi için karakter sesi adayı. Rol — " + ROL[ad[0]] + """. Sert ve dürüst değerlendir: {"algilanan_yas": "", "cinsiyet": "", "rol_uyumu_10": 0, "oyunculuk_10": 0, "dogallik_10": "gerçek dublaj sanatçısı gibi 10, yapay makine sesi 1", "turkce_telaffuz_10": 0, "yanlis_okunan": ["yanlış ya da tuhaf okunan kelimeler"], "kusur": "patlama, cızırtı, yutma, abartı var mı", "tek_cumle": ""}"""
    json.dump(sor(v, soru), open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
DUBLAJ = "Usta bir dublaj yönetmenisin. Bu parçayı ses için dinle; görüntü yalnız kimin konuştuğunu anlamaya yarar. YALNIZ duyduğuna dayan, emin olmadığına null yaz. Yanıt Türkçe ve yalnız JSON. Replikleri aynen dökme. Zaman: videonun başından saniye.\n" + """{"dil": "konuşulan dil", "kisiler": [{"kim": "karakter adı (emin değilsen tarif)", "en_iyi_anlar": [{"bas": 0, "bit": 0, "durum": "kızgın/alaycı/ikna/korku/sakin emir vb."}], "yas": "", "perde": "çok kalın/kalın/orta/ince", "ses_dokusu": "pürüzlü, temiz, göğüsten, genizden vb.", "hiz": "saniyede yaklaşık sözcük", "sozcuk_arasi_durak": "var mı, nerede", "cumle_sonu": "düşüyor/asılı/keskin kesiyor", "vurgu": "hangi sözcüğe, nasıl", "nefes": "", "ses_yuksekligi": "uzağa mı yakına mı konuşuyor", "duygu_nasil_veriliyor": "", "yapay_sesle_taklit_talimati": "aynı ETKİYİ verecek, oyuncu adı anmayan 2 cümlelik okuma yönergesi"}], "ortak_kurallar": ["bu seslendirmeyi inandırıcı kılan somut, uygulanabilir kurallar"], "konusma_gecisleri": "karşılıklı konuşmada iki replik arası kaç saniye, üst üste binme var mı", "mekan_sesi": "yankı, oda, ortam sesi", "muzik": "konuşma altında var mı"}"""
def dublaj(k, isler):
    """isler: «videoid:bas:bit» (sn). Tanınmış dublajların OKUMA üslubu çıkarılır; gerçek kişinin sesi kopyalanmaz (02.01.2027)."""
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(k, exist_ok=True)
    def bir(i):
        v, b, e = i.rsplit(":", 2); y = f"{k}/{v}-{int(b):05d}.dublaj.json"
        if os.path.exists(y): return
        try: json.dump(sor(v, DUBLAJ, ilk=int(e), bas=int(b), fps=.5, dusuk=True), open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        except (SystemExit, Exception) as h: print("ALINAMADI", i, str(h)[:200])
    with ThreadPoolExecutor(4) as h: list(h.map(bir, isler))
KIYAS = {"d": ("oAz-X0sQsQQ:1640:1735", "Kureyş ileri gelenlerinin karşılıklı konuşması"), "u": ("oAz-X0sQsQQ:1740:1860", "Ümeyye bin Halef (Bilâl'e eziyet ettiren reis)"), "c": ("oAz-X0sQsQQ:1685:1735", "Ebû Cehil"), "k": ("oAz-X0sQsQQ:1500:1566", "Sümeyye; yalnız doğallık ölçüsü olarak")}
def kiyas(k, sesler):
    """Aday okuma, filmdeki dublajla yan yana dinletilir; ölçülen SES BENZERLİĞİ değil okuma ustalığı. Her aday iki kez sorulur."""
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(k, exist_ok=True)
    def bir(i):
        f, n = i; ad = f.split("=")[0] if "=" in f else os.path.basename(f).replace("-butun.mp3", ""); y = f"{k}/{ad}.{n}.kiyas.json"; (ref, kim) = KIYAS[ad[0]]; v, b, e = ref.rsplit(":", 2)
        if os.path.exists(y): return
        soru = f"Usta ve acımasız bir dublaj yönetmenisin. Önce video parçasında {kim} okumasını dinle: bu, ustalık ölçün. Sonra ekteki ayrı ses kaydını dinle (aynı rol için yeni aday, başka replikler). Ses rengi benzerliğini DEĞİL okuma ustalığını kıyasla. Yalnız JSON, Türkçe: " + """{"ritim_10": 0, "vurgu_10": 0, "cumle_sonu_10": 0, "yansitma_10": "sesi karşısındakine atıyor mu", "dogallik_10": 0, "kasinti_10": "10 çok kasıntılı", "karakter_10": 0, "genel_10": 0, "yapay_duran_an": "", "en_buyuk_eksik": "", "duzeltme": "tek cümle"}"""
        try: json.dump(sor(v, soru, ilk=int(e), bas=int(b), fps=.5, ek=f.split("=")[-1], dusuk=True), open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        except (SystemExit, Exception) as h: print("ALINAMADI", ad, str(h)[:200])
    with ThreadPoolExecutor(4) as h: list(h.map(bir, [(f, n) for f in sesler if f.endswith("-butun.mp3") or "=" in f for n in (1, 2, 3)]))
def kanal(kid, k):
    """Kanalın herkese açık Videolar ve Shorts sayfalarındaki liste. RSS beslemesi robots ile kapalı olduğundan kullanılmaz."""
    o = {}
    def gez(x):
        if isinstance(x, dict):
            l = x.get("lockupViewModel")
            if l and l.get("contentId"): t = re.findall(r'"content": "([^"]+)"', json.dumps(l, ensure_ascii=False)); s = re.findall(r'"text": "(\d+:[\d:]+)"', json.dumps(l)); o[l["contentId"]] = {"baslik": t[0] if t else "", "izlenme": next(iter(re.findall(r"([\d.,]+[KM]?) views", json.dumps(l))), ""), "ne_zaman": next((q for q in t if "ago" in q), ""), "sure": s[0] if s else ""}
            v = x.get("videoRenderer")
            if v: o[v["videoId"]] = {"baslik": v["title"]["runs"][0]["text"], "izlenme": v.get("viewCountText", {}).get("simpleText", ""), "ne_zaman": v.get("publishedTimeText", {}).get("simpleText", ""), "sure": v.get("lengthText", {}).get("simpleText", "")}
            h = x.get("shortsLockupViewModel")
            if h:
                m = re.search(r'"videoId": "([\w-]{11})"', json.dumps(h)); u = h.get("overlayMetadata", {})
                if m: o[m.group(1)] = {"baslik": u.get("primaryText", {}).get("content", ""), "izlenme": u.get("secondaryText", {}).get("content", ""), "sure": "shorts"}
            for q in x.values(): gez(q)
        elif isinstance(x, list):
            for q in x: gez(q)
    for sekme in ("videos", "shorts"):
        h = requests.get(f"https://www.youtube.com/channel/{kid}/{sekme}?hl=en", headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en", "Cookie": "SOCS=CAI"}, timeout=60)
        m = re.search(r"var ytInitialData = (\{.*?\});</script>", h.text); print(sekme, h.status_code, bool(m))
        if m: gez(json.loads(m.group(1)))
    os.makedirs(k, exist_ok=True); json.dump(o, open(f"{k}/tablo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(len(o), "video")
    for i, v in o.items(): print(i, "|", v["baslik"], "|", v["izlenme"], "|", v["sure"])
if __name__ == "__main__":
    if sys.argv[1] == "kanal": kanal(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "dublaj": dublaj(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "kiyas": kiyas(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "karakter": [karakter(sys.argv[2], v) for v in sys.argv[3:]]
    elif sys.argv[1] == "ses": [ses(sys.argv[2], v) for v in sys.argv[3:]]
    else: [coz(sys.argv[2], v) for v in sys.argv[3:]]
