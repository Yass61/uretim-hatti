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
    from okunus import okunus
    F = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); t = 0.0; konus = []; parca = []; cik = []
    for i, c in enumerate(F["cekimler"]):
        c.pop("esas", None); eski = c["sure"]; y = c.get("bas", .3)
        for j, s in enumerate(c.get("soz", [])):
            a = F["sesler"][s["kim"]]; w = f"{K}/s{i}_{j}.wav"
            for deneme in range(3):
                try: oku = okunus(s["metin"]); mp3 = gemini(oku, {"ses": a["ses"], "stil": s.get("stil") or a["stil"]})
                except RuntimeError as h: print("ses hatası", h); continue
                open(w + ".mp3", "wb").write(mp3); _kirp(w + ".mp3", w, a.get("tempo", 1.0)); d = _sure(w); hiz = len(oku) / d; duy = dinle(mp3)
                oran = difflib.SequenceMatcher(None, sade(oku), sade(duy)).ratio() if duy else None
                print(f"{i}.{j} {s['kim']}: {d:.2f} sn, {hiz:.1f} harf/sn, benzerlik {oran if oran is None else round(oran, 2)} | {duy}")
                if 6 <= hiz <= 22 and (oran is None or oran > .85): break
            else: raise SystemExit(f"ses denetimden geçmedi: {s['metin']}")
            parca.append((w, t + y, None)); konus.append({"bas": t + y, "bit": t + y + d, "ad": a.get("ad", ""), "metin": s["metin"]}); y += d + s.get("ara", .35)
        if c.get("soz"): c["sure"] = max(c.get("en_az", 0), y - c["soz"][-1].get("ara", .35) + c.get("son", .4))
        if c.get("tilavet"):                                        # âyet bir kez, ortasından kesilmeden okunur
            import tilavet
            from kurgu import ayet_oku
            sr, ay = c["tilavet"]; m = f"{K}/tilavet.mp3"; tilavet.indir(json.load(open("ayar.json", encoding="utf-8"))["tilavet"]["okuyucu"], sr, ay, m); w = f"{K}/tilavet.wav"; _kirp(m, w); d = _sure(w); print("tilavet", round(d, 1), "sn")
            parca.append((w, t + y, None)); a = ayet_oku(sr, ay); F["ayet"] = {"bas": t + .3, "bit": t + y + d + .4, "arapca": a["arapca"], "meal": a["diyanet"]}; c["sure"] = y + d + c.get("son", .8)
        if c.get("ic_bekle"): c["sure"] = max(c["sure"], F["ic_ses"]["bit"] - t + .35)      # tilavet bitmeden kesilmez
        c["sure"] = round(c["sure"] * 24) / 24; c["esas"] = eski
        for et, ad, db in c.get("efekt", []): parca.append((f"anime/efekt/{ad}.wav", t + et * c["sure"] / eski, f"volume={db}dB"))
        ic = F.get("ic_ses")
        if ic and ic["cekim"] == c.get("ad"):                        # kapının ardından gelen tilavet: âyetler tam okunur, boğuk duyulur
            import tilavet
            ot = konus[-1]["bit"] + .2; ok = json.load(open("ayar.json", encoding="utf-8"))["tilavet"]["okuyucu"]
            for sr, ay in ic["ayet"]: m = f"{K}/ic{sr}_{ay}.mp3"; w = m[:-3] + "wav"; tilavet.indir(ok, sr, ay, m); _kirp(m, w); parca.append((w, ot, f"loudnorm=I=-18:TP=-2,lowpass=f=1500,aecho=0.8:0.5:60|110:0.25|0.15,volume={ic['db']}dB")); konus.append({"bas": ot, "bit": ot + _sure(w), "ad": ic.get("ad", ""), "metin": ic["meal"]}); ot += _sure(w) + .25
            ic["bit"] = ot
            print("iç tilavet bitişi", round(ot, 2))
        if c.get("kaynak"): F.setdefault("ust", []).append({"bas": t + .2, "bit": t + c["sure"] - .15, "metin": c["kaynak"], "tur": "kaynak"})
        if c.get("baslik"): F.setdefault("ust", []).append({"bas": t + .15, "bit": t + min(c["sure"], 4.2) - .1, "metin": c["baslik"], "tur": "baslik"})
        t += c["sure"]; s2 = c.pop("sonra", None); cik.append(c)
        if s2:                                                       # aynı söz iki çekime bölünür
            u = c["sure"]; c["sure"] = round(u * s2["oran"] * 24) / 24; e = s2["cekim"]; e["esas"] = e["sure"]; e["sure"] = round((u - c["sure"]) * 24) / 24; c["esas"] = eski * s2["oran"]; cik.append(e)
    F["konusma"] = konus; F["cekimler"] = cik; json.dump(F, open(f"{K}/film.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("toplam", round(t, 2), "sn")
    g = ["-f", "lavfi", "-t", f"{t:.3f}", "-i", "anoisesrc=color=brown:sample_rate=48000:amplitude=0.5:seed=4"]; f = [f"[0:a]lowpass=f=420,highpass=f=70,tremolo=f=0.13:d=0.5,volume={F.get('ruzgar', .09)},afade=t=in:d=0.6,afade=t=out:st={t - .8:.3f}:d=0.8[a0]"]
    for n, (w, b, sz) in enumerate(parca, 1): g += ["-i", w]; f.append(f"[{n}:a]{sz or 'loudnorm=I=-16:TP=-2'},aresample=48000,adelay={int(b * 1000)}:all=1[a{n}]")
    n = len(parca) + 1; f.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.89[o]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *g, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2", f"{K}/ses.wav"], check=True)
if __name__ == "__main__": main()
