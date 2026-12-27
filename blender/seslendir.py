"""Filmin konuşmalarını kişi başına ayrı Gemini sesiyle okutur, çekim sürelerini sese göre kurar.
  python blender/seslendir.py <film.json> <çıkış klasörü>   → film.json (süreleri kesin) + ses.wav
Çekimde: "soz": [{"kim": "havle", "metin": "...", "stil"?: "..."}], "bas": sözden önceki boşluk, "son": sonraki boşluk.
Filmde: "sesler": {"havle": {"ses": "Sulafat", "stil": "...", "ad": "Havle"}}. Konuşma yoksa süre aynen kalır.
"""
import base64, difflib, hashlib, json, os, re, subprocess, sys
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
            oku = okunus(s.get("oku") or s["metin"]); stil = s.get("stil") or a["stil"]; bel = os.environ.get("SES_BELLEK"); by = bel and f"{bel}/{hashlib.sha1(json.dumps([oku, a['ses'], stil, s.get('tekrar', 0)]).encode()).hexdigest()[:16]}.mp3"
            for deneme in range(3):
                try: mp3 = open(by, "rb").read() if by and os.path.exists(by) else gemini(oku, {"ses": a["ses"], "stil": stil})
                except RuntimeError as h: print("ses hatası", h); continue
                open(w + ".mp3", "wb").write(mp3); _kirp(w + ".mp3", w, a.get("tempo", 1.0)); d = _sure(w); hiz = len(oku) / d; duy = dinle(mp3)
                oran = difflib.SequenceMatcher(None, sade(oku), sade(duy)).ratio() if duy else None
                print(f"{i}.{j} {s['kim']}: {d:.2f} sn, {hiz:.1f} harf/sn, benzerlik {oran if oran is None else round(oran, 2)} | {duy}")
                if 6 <= hiz <= 22 and (oran is None or oran > .85):
                    if by: os.makedirs(bel, exist_ok=True); open(by, "wb").write(mp3)
                    break
            else: raise SystemExit(f"ses denetimden geçmedi: {s['metin']}")
            parca.append((w, t + y, None)); konus.append({"bas": t + y, "bit": t + y + d, "ad": a.get("ad", ""), "metin": s["metin"], "bol": s.get("bol"), "obol": s.get("obol")}); y += d + s.get("ara", .35)
        if c.get("soz"): c["sure"] = max(c.get("en_az", 0), y - c["soz"][-1].get("ara", .35) + c.get("son", .4))
        if c.get("tilavet"):                                        # âyet bir kez, ortasından kesilmeden okunur
            import tilavet
            from kurgu import ayet_oku
            sr, ay = c["tilavet"]; ay = ay if isinstance(ay, list) else [ay]; okuyucu = json.load(open("ayar.json", encoding="utf-8"))["tilavet"]["okuyucu"]; T0 = t + y; ar = []
            for q in ay: m = f"{K}/tilavet{q}.mp3"; w = m[:-3] + "wav"; tilavet.indir(okuyucu, sr, q, m); _kirp(m, w); d = _sure(w); print("tilavet", q, round(d, 1), "sn"); parca.append((w, t + y, "loudnorm=I=-15:TP=-2")); y += d + .2; ar.append(ayet_oku(sr, q))
            F["ayet"] = {"bas": t + .2, "bit": t + y + .3, "arapca": " ۝ ".join(x["arapca"].strip() for x in ar), "meal": c.get("meal") or ar[-1]["diyanet"], "yer": c.get("ayet_yer", 230)}; F["sessiz"] = [T0 - .3, t + y + .2]; c["sure"] = y + c.get("son", .8)
        if c.get("ic_bekle"): c["sure"] = max(c["sure"], F["ic_ses"]["bit"] - t + .35)      # tilavet bitmeden kesilmez
        c["sure"] = round(c["sure"] * 24) / 24; c["esas"] = eski
        for et, ad, db in c.get("efekt", []): parca.append((f"anime/efekt/{ad}.wav", t + et * c["sure"] / eski, f"volume={db}dB"))
        for et, ad, db, *ek in c.get("ses", []): son_ = max(.4, c["sure"] - et + .25); parca.append((f"anime/efekt/k/{ad}.ogg", t + et, (ek[0] + "," if ek else "") + f"atrim=0:{son_:.2f},afade=t=out:st={son_ - .3:.2f}:d=0.3,volume={db}dB"))      # et = çekim başından saniye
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
        if isinstance(s2, list):                                     # aynı söz birden çok çekime bölünür: oran = o çekimin başladığı yer
            u = c["sure"]; snr = [0] + [q["oran"] for q in s2] + [1]; hep = [c] + [q["cekim"] for q in s2]; cik.pop()
            for q, a0, a1 in zip(hep, snr, snr[1:]): q.setdefault("esas", q["sure"]); q["sure"] = round(a1 * u * 24) / 24 - round(a0 * u * 24) / 24; cik.append(q)
        elif s2:                                                     # aynı söz iki çekime bölünür
            u = c["sure"]; c["sure"] = round(u * s2["oran"] * 24) / 24; e = s2["cekim"]; e["esas"] = e["sure"]; e["sure"] = round((u - c["sure"]) * 24) / 24; c["esas"] = eski * s2["oran"]; cik.append(e)
    F["konusma"] = konus; F["cekimler"] = cik; json.dump(F, open(f"{K}/film.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("toplam", round(t, 2), "sn")
    ort = []; b_ = 0.0                                               # "ortam": [ad, dB]; art arda aynıysa tek parça, tilavette sessiz
    for c in cik:
        o = c.get("ortam"); o = tuple(o) if o else None
        if ort and ort[-1][0] == o: ort[-1][2] = b_ + c["sure"]
        else: ort.append([o, b_, b_ + c["sure"]])
        b_ += c["sure"]
    for o, b0, b1 in ort:
        if o: d_ = b1 - b0 + .5; b0 = max(0, b0 - .25); parca.append((f"anime/efekt/k/{o[0]}.ogg", b0, f"aloop=loop=-1:size=2000000,atrim=0:{d_:.2f},afade=t=in:d=0.5,afade=t=out:st={d_ - .6:.2f}:d=0.6,volume={o[1]}dB" + (f",volume=0:enable='between(t,{F['sessiz'][0] - b0:.2f},{F['sessiz'][1] - b0:.2f})'" if F.get("sessiz") else "")))
    g = ["-f", "lavfi", "-t", f"{t:.3f}", "-i", "anoisesrc=color=brown:sample_rate=48000:amplitude=0.5:seed=4"]; f = [f"[0:a]lowpass=f=420,highpass=f=70,tremolo=f=0.13:d=0.5,volume={F.get('ruzgar', .09)},afade=t=in:d=0.6,afade=t=out:st={t - .8:.3f}:d=0.8[a0]"]
    for n, (w, b, sz) in enumerate(parca, 1): g += ["-i", w]; f.append(f"[{n}:a]{sz or 'loudnorm=I=-16:TP=-2'},aresample=48000,adelay={int(b * 1000)}:all=1[a{n}]")
    if F.get("ugultu"):                                              # çalgısız gerilim: derin uğultu + rüzgâr, çekimin "gerilim" değerini izler; tilavette tam sessiz
        import numpy as np, wave
        SR = 48000; N = int(t * SR); z = np.arange(N) / SR; kt = 200; nk = int(t * kt) + 2; eg = np.zeros(nk); b_ = 0
        for c in cik: eg[int(b_ * kt):int((b_ + c["sure"]) * kt) + 1] = c.get("gerilim", .4); b_ += c["sure"]
        if F.get("sessiz"): eg[int(F["sessiz"][0] * kt):int(F["sessiz"][1] * kt)] = 0
        g_ = np.exp(-np.linspace(-2.5, 2.5, 180) ** 2); eg = np.convolve(np.pad(eg, 90, mode="edge"), g_ / g_.sum(), "same")[90:90 + nk]
        if F.get("sessiz"): eg[int((F["sessiz"][0] + .25) * kt):int((F["sessiz"][1] - .1) * kt)] = 0
        eg = np.interp(z, np.arange(nk) / kt, eg); s_ = sum(a_ * np.sin(2 * np.pi * fr * z + 1.7 * np.sin(2 * np.pi * lf * z + fr)) for fr, a_, lf in ((36.7, .5, .07), (55, .5, .11), (55.4, .4, .05), (73.4, .28, .09), (110.2, .13, .13), (146.8, .05, .17)))
        r_ = np.random.default_rng(4).normal(size=N // 40 + 2); r_ = np.interp(z, np.arange(len(r_)) * 40 / SR, r_) * (.6 + .4 * np.sin(2 * np.pi * .13 * z)); s_ = (s_ * eg * F.get('ugultu_guc', .20) + r_ * np.minimum(eg, .5) * (0 if any(c.get('ortam') for c in cik) else .07)) * np.minimum(1, z / .4) * np.minimum(1, (t - z) / 1.0)
        with wave.open(f"{K}/ugultu.wav", "wb") as v_: v_.setnchannels(1); v_.setsampwidth(2); v_.setframerate(SR); v_.writeframes((np.clip(s_, -1, 1) * 32000).astype("<i2").tobytes())
        f[0] = "[0:a]volume=0[a0]"; g += ["-i", f"{K}/ugultu.wav"]; parca.append((None, 0, None)); f.append(f"[{len(parca)}:a]aresample=48000[a{len(parca)}]")
    n = len(parca) + 1; f.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.89[o]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *g, "-filter_complex", ";".join(f), "-map", "[o]", "-ac", "2", f"{K}/ses.wav"], check=True)
if __name__ == "__main__": main()
