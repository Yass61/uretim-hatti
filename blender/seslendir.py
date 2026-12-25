"""Filmin konuşmalarını kişi başına ayrı Gemini sesiyle okutur, çekim sürelerini sese göre kurar.
  python blender/seslendir.py <film.json> <çıkış klasörü>   → film.json (süreleri kesin) + ses.wav
Çekimde: "soz": [{"kim": "havle", "metin": "...", "stil"?: "..."}], "bas": sözden önceki boşluk, "son": sonraki boşluk.
Filmde: "sesler": {"havle": {"ses": "Sulafat", "stil": "...", "ad": "Havle"}}. Konuşma yoksa süre aynen kalır.
"""
import base64, difflib, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def sade(m): return re.sub(r"[^a-zçğıöşü ]", "", m.replace("İ", "i").replace("I", "ı").lower().replace("â", "a").replace("î", "i").replace("û", "u"))
def dinle(mp3):
    """Sesi yazıya döktürür; okunanla metin karşılaştırılır. Cevap alınamazsa None."""
    import requests
    try:
        r = requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent", timeout=120,
            params={"key": os.environ.get("GEMINI_GORSEL_API_KEY") or os.environ["GEMINI_API_KEY"]},
            json={"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(mp3).decode()}}, {"text": "Bu Türkçe konuşmayı harfi harfine yaz. Yalnız duyduğun sözü yaz."}]}]})
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as h: print("dinleme denetimi yapılamadı:", type(h).__name__); return None

def main():
    from ses import _kirp, _sure
    from ses_provasi import gemini
    F = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); t = 0.0; konus = []; parca = []
    for i, c in enumerate(F["cekimler"]):
        c["esas"] = c["sure"]; y = c.get("bas", .3)
        for j, s in enumerate(c.get("soz", [])):
            a = F["sesler"][s["kim"]]; w = f"{K}/s{i}_{j}.wav"
            for deneme in range(3):
                try: mp3 = gemini(s["metin"], {"ses": a["ses"], "stil": s.get("stil") or a["stil"]})
                except RuntimeError as h: print("ses hatası", h); continue
                open(w + ".mp3", "wb").write(mp3); _kirp(w + ".mp3", w, a.get("tempo", 1.0)); d = _sure(w); hiz = len(s["metin"]) / d; duy = dinle(mp3)
                oran = difflib.SequenceMatcher(None, sade(s["metin"]), sade(duy)).ratio() if duy else None
                print(f"{i}.{j} {s['kim']}: {d:.2f} sn, {hiz:.1f} harf/sn, benzerlik {oran if oran is None else round(oran, 2)} | {duy}")
                if 6 <= hiz <= 22 and (oran is None or oran > .85): break
            else: raise SystemExit(f"ses denetimden geçmedi: {s['metin']}")
            parca.append((w, t + y)); konus.append({"bas": t + y, "bit": t + y + d, "ad": a.get("ad", ""), "metin": s["metin"]}); y += d + s.get("ara", .35)
        if c.get("soz"): c["sure"] = max(c.get("en_az", 0), y - c["soz"][-1].get("ara", .35) + c.get("son", .4))
        c["sure"] = round(c["sure"] * 24) / 24; t += c["sure"]
    F["konusma"] = konus; json.dump(F, open(f"{K}/film.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("toplam", round(t, 2), "sn")
    g = ["-f", "lavfi", "-t", f"{t:.3f}", "-i", "anoisesrc=color=brown:sample_rate=48000:amplitude=0.5:seed=4"]; f = [f"[0:a]lowpass=f=420,highpass=f=70,tremolo=f=0.13:d=0.5,volume={F.get('ruzgar', .09)},afade=t=in:d=0.6,afade=t=out:st={t - .8:.3f}:d=0.8[a0]"]
    for n, (w, b) in enumerate(parca, 1): g += ["-i", w]; f.append(f"[{n}:a]loudnorm=I=-16:TP=-2,aresample=48000,adelay={int(b * 1000)}:all=1[a{n}]")
    n = len(parca) + 1; f.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.89[o]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *g, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2", f"{K}/ses.wav"], check=True)
if __name__ == "__main__": main()
