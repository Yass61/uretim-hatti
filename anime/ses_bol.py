"""Anlatımı paragraf paragraf TEK NEFESTE okutur, sonra cümlelere böler (01.01.2027, Yasin: «çok kasıyor, masal anlatımı gibi olmalı»; cümle cümle okutmak kasıntı yapıyordu).
  python3 anime/ses_bol.py <liste.json> <çıkış klasörü>
Liste: anlatici {ses, stil, model}, paragraf {p1: [v1, v2]}, soz {v1: metin}, tilavet {ad: [sure, âyet]}.
Kelime zamanları faster-whisper ile bulunur (ücretsiz, işlemci). Model üslup tarifini de okursa metinden öncesi atılır. zaman.json: cümleden önceki doğal boşluk."""
import difflib, json, os, re, subprocess, sys
import numpy as np
K0 = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [K0, K0 + "/anime"]
SR = 48000
def duz(s): return [w for w in re.sub(r"[^a-zçğıöşü0-9 ]", "", s.replace("İ", "i").replace("I", "ı").lower().translate(str.maketrans("âîû", "aiu")).replace("-", " ").replace("’", "").replace("'", "")).split() if w]
def oku(y): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", y, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def sessiz(a, b, e):                                               # [b, e] arasında en sessiz 60 ms'nin ortası
    b = max(0, b); e = min(len(a) / SR, max(e, b + .08)); n = int(.06 * SR); x = a[int(b * SR):int(e * SR)] ** 2; c = np.convolve(x, np.ones(n) / n, "valid") if len(x) > n else np.array([0.]); return b + (int(np.argmin(c)) + n / 2) / SR
def hizala(cumleler, kelimeler):
    """cumleler: [[sözcük]], kelimeler: [(sözcük, bas, bit)] → her cümlenin (ilk, son) sözcüğünün zamanı ve eşleşme oranı"""
    duzm = [(w, i) for i, c in enumerate(cumleler) for w in c]; A = [w for w, _ in duzm]; B = [k[0] for k in kelimeler]; es = {}
    def yakin(a0, a1, b0, b1):                                     # eşleşmeyen aralıkta harf benzerliği
        for a in range(a0, a1):
            q = [(difflib.SequenceMatcher(None, A[a], B[b]).ratio(), b) for b in range(b0, b1) if b not in es.values()]
            if q and max(q)[0] > .55: es[a] = max(q)[1]
    for t, a0, a1, b0, b1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if t == "equal": es.update(zip(range(a0, a1), range(b0, b1)))
        elif t == "replace": yakin(a0, a1, b0, b1)
    S = []
    for i in range(len(cumleler)):
        n = [j for j, (_, c) in enumerate(duzm) if c == i]; v = [es[j] for j in n if j in es]
        S.append((kelimeler[min(v)][1], kelimeler[max(v)][2], len(v) / len(n)) if v else None)
    return S
def bol(y, cumleler, adlar, K, model):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", y, "-af", "loudnorm=print_format=summary", "-f", "null", "-"], capture_output=True, text=True).stderr; g = -16 - float(o.split("Input Integrated:")[1].split()[0])
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", y, "-af", f"volume={g}dB,alimiter=limit=0.84:attack=4:release=60:level=0:latency=1", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)   # düzey paragrafın bütününe verilir; cümle cümle yükseltmek okumayı dalgalandırıyordu
    b16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", y, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)   # dosya yerine dizi: kitaplığın kendi okuyucusu yeni sürümle açılmıyor
    parca, _ = model.transcribe(b16, language="tr", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    kel = [(d[0], w.start, w.end) for s in parca for w in s.words or [] for d in [duz(w.word)] if d]; S = hizala([duz(c) for c in cumleler], kel); Z = {}
    if any(s is None or s[2] < .5 for s in S): raise ValueError(f"{os.path.basename(y)}: eşleşmedi {[(k, s and round(s[2], 2)) for k, s in zip(adlar, S)]}")
    kes = [sessiz(a, S[0][0] - .5, S[0][0] + .03)] + [sessiz(a, p[1] - .08, n[0] + .08) for p, n in zip(S, S[1:])] + [min(len(a) / SR, S[-1][1] + .5)]
    for i, ad in enumerate(adlar):
        x = a[int(kes[i] * SR):int(kes[i + 1] * SR)].copy(); k = int(.008 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "160k", f"{K}/{ad}.mp3"], input=x.tobytes(), check=True)
        Z[ad] = dict(once=round(S[i][0] - S[i - 1][1], 2) if i else None, sure=round(S[i][1] - S[i][0], 2), eslesme=round(S[i][2], 2)); print(ad, Z[ad], flush=True)
    x = a[int(kes[0] * SR):int(kes[-1] * SR)]; subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-16:TP=-1.5", "-b:a", "160k", y.replace("-ham.mp3", "-butun.mp3")], input=x.tobytes(), check=True)   # kesilmemiş paragraf
    return Z
if __name__ == "__main__":
    from faster_whisper import WhisperModel
    from okunus import okunus
    from ses_provasi import MOTORLAR
    L = json.load(open(sys.argv[1], encoding="utf-8")); K = sys.argv[2]; os.makedirs(K, exist_ok=True); z = f"{K}/zaman.json"; Z = json.load(open(z)) if os.path.exists(z) else {}; W = WhisperModel("medium", device="cpu", compute_type="int8")
    for p, adlar in L["paragraf"].items():
        if all(a in Z and os.path.exists(f"{K}/{a}.mp3") for a in adlar): continue
        c = [okunus(L["soz"][a]) for a in adlar]
        for d in range(3):                                         # okuma metne uymuyorsa yeniden okutulur
            open(f"{K}/{p}-ham.mp3", "wb").write((lambda q: MOTORLAR[q.get("motor", "gemini")][0](" ".join(c), q))({**L["anlatici"], **L.get("ozel", {}).get(p, {})}))
            try: Z.update(bol(f"{K}/{p}-ham.mp3", c, adlar, K, W)); break
            except ValueError as h: print("yeniden:", h, flush=True)
        else: sys.exit(f"DUR: {p} üç kez metne uymadı")
        json.dump(Z, open(z, "w"), indent=1)
    for ad, (s, ay) in L.get("tilavet", {}).items():
        from tilavet import indir
        if not os.path.exists(f"{K}/{ad}.mp3"): indir(json.load(open(K0 + "/ayar.json", encoding="utf-8")).get("tilavet", {}).get("okuyucu", "Ghamadi_40kbps"), s, ay, f"{K}/{ad}.mp3")
