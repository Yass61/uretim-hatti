"""Furkan dizisi: bölüm planından (çekimler + cümleler) film.json, ses ve son video. Kurallar: konular/TARZ.md, konular/ses-kilavuzu.md (B okuması).
Çekim: ad, kare | video, kam=(z0,z1,x0,y0[,x1,y1]), etki, on (sözden önce sn), sonra (sözden sonra sn), soz=[(ses, tip, metin[, bol])], ortam=(ad, dB), efekt=[(sn, ad, kazanç)]; tilavet=(ses, sure, âyet, meal); baslik=metin."""
import json, os, subprocess, sys
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0] = [KOK, KOK + "/anime"]
SR = 48000; D = KOK + "/anime/efekt/k/"
TIP = dict(acilis=(1.10, .6), duz=(1.17, .4), dusman=(1.17, .6), sahabe=(1.12, .7), resul=(1.05, .9), merak=(1.10, .8))   # tempo, sözden sonra boşluk
def sh(c, i=None): return subprocess.run(c, shell=True, input=i, capture_output=True)
def oku(y, af="anull"): return np.frombuffer(sh(f'ffmpeg -v error -i "{y}" -af "{af},aresample=48000" -ac 1 -ar 48000 -f f32le -').stdout, np.float32).copy()
def lufs(a): return float(sh("ffmpeg -hide_banner -f f32le -ar 48000 -ac 1 -i - -af loudnorm=print_format=summary -f null -", a.astype(np.float32).tobytes()).stderr.decode().split("Input Integrated:")[1].split()[0])
def sinirla(a, t=.84):                                            # önden bakan sınırlayıcı; tanh tepeleri ezip çıtırtı yapıyordu (01.01.2027)
    return np.frombuffer(sh(f"ffmpeg -v error -f f32le -ar 48000 -ac 1 -i - -af alimiter=limit={t}:attack=4:release=60:level=0:latency=1 -f f32le -", a.astype(np.float32).tobytes()).stdout, np.float32).copy()
def soz(y, tempo, h=-16):
    a = oku(y, f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={tempo},highpass=f=80"); a = a if h is None else a * 10 ** ((h - lufs(a)) / 20); return sinirla(a)
def bendir(kum=True):
    n = int(2.1 * SR); t = np.arange(n) / SR; r = np.random.default_rng(7); ph = 2 * np.pi * np.cumsum(112 * (1 + .10 * np.exp(-t * 28))) / SR; f = np.fft.rfftfreq(n, 1 / SR)
    b = sum(g * np.sin(ph * k + p) * np.exp(-t * d) for k, g, d, p in ((1, .8, 4.2, 0), (1.59, .75, 6, .6), (2.14, .6, 8, 1.1), (2.3, .4, 9, 2), (2.65, .3, 12, .3), (3.16, .18, 16, .9)))
    s = np.fft.irfft(np.fft.rfft(r.standard_normal(n)) * np.exp(-((f - 1500) / 1300) ** 2), n); b += .35 * s / abs(s).max() * np.exp(-t * 85); b *= np.minimum(1, t / .0015); b /= abs(b).max()
    if kum:
        q = np.fft.irfft(np.fft.rfft(r.standard_normal(n)) * np.exp(-((f - 4200) / 1900) ** 2), n); gr = np.convolve((r.random(n) < .004) * r.random(n), np.exp(-np.arange(400) / 90), "same")
        b += .25 * q / abs(q).max() * (.35 + .65 * gr / gr.max()) * np.clip((t - .05) / .15, 0, 1) * np.exp(-np.clip(t - .3, 0, 9) * 2.6)
    return b * .7
def ortam_oku(ad):
    f = {"sicak": ("ruzgar_acik", "highpass=f=500,lowpass=f=5000"), "ruzgar": ("ruzgar_acik", "highpass=f=150,equalizer=f=3000:t=q:w=1:g=-3")}.get(ad, (ad, "highpass=f=150"))
    a = oku(D + f[0] + ".ogg", f[1]); k = SR; a = np.concatenate([a[k // 2:-k // 2]]) if len(a) > 4 * SR else a; k = min(SR // 2, len(a) // 4); g = np.linspace(0, 1, k); a[:k] = a[:k] * g + a[-k:] * (1 - g); a = a[:-k]; return a * 10 ** ((-16 - lufs(np.resize(a, 20 * SR))) / 20)
def akit(c, G):   # yavaşlatılan klipte ara kareler hareketten hesaplanır; tekrar eden kare takılma yapıyordu
    hz = (c["vson"] - c["vbas"]) / c["sure"]
    if hz >= .97: return
    y = f"ak_{c['ad']}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(c["vbas"]), "-t", str(c["vson"] - c["vbas"]), "-i", f"{G}/{c['video']}", "-an", "-vf", f"setpts=(PTS-STARTPTS)/{hz:.5f},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,tpad=stop_mode=clone:stop_duration=1", "-t", str(c["sure"] + .2), "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"{G}/{y}"], check=True)
    c.update(video=y, vbas=0, vson=c["sure"])
def kur(ad, P, SES, G, cikti, kaynak=None, yalniz_plan=False):
    """P çekim listesi, SES seslendirme klasörü, G kare/klip klasörü."""
    from kurgu import ayet_oku
    T = 0; C = []; KON = []; UST = []; AY = None; K = []; ORT = []
    for i, c in enumerate(P):
        t = c.get("on", 0); f = dict(ad=c["ad"], akici=True); bas = T
        if c.get("baslik"): UST.append(dict(tur="baslik", metin=c["baslik"], bas=T + .3, bit=T + 2.75)); K.append((T + .4, bendir(), 1)); ORT += [(T, None, .15), (T + 2.4, c["ortam"], .4)]; t = 2.9; f["baslik"] = c["baslik"]
        elif c.get("ortam"): ORT.append((T, c["ortam"], c.get("gec", .4)))
        for s in c.get("soz", []):
            te, bos = TIP[s[1]]; a = soz(f"{SES}/{s[0]}.mp3", te)
            if s[1] == "resul": ORT.append((T + t - .1, -9, .7)); t += .6
            K.append((T + t, a, 1)); q = dict(ad="", metin=s[2].replace("|", " "), bas=round(T + t, 3), bit=round(T + t + len(a) / SR, 3)); q.update({"bol": s[2].split("|")} if "|" in s[2] else {}); KON.append(q); t += len(a) / SR + bos
            if s[1] == "resul": ORT.append((T + t - bos, 9, .9))
            f.setdefault("soz", []).append(dict(metin=q["metin"]))
        if c.get("tilavet"):
            y, su, ay, meal = c["tilavet"]; a = oku(f"{SES}/{y}.mp3"); a = a * 10 ** ((-17 - lufs(a)) / 20); ORT.append((T + t, None, 1.0)); t += 1.8; K.append((T + t, a, 1)); AY = dict(arapca=ayet_oku(su, ay)["arapca"], meal=meal, bas=T + t - .3, bit=T + t + len(a) / SR + 1.2, yer=c.get("yer", 230)); t += len(a) / SR + 1.5; f["tilavet"] = [su, ay]
        for e in c.get("efekt", []): K.append((T + (e[0] if e[0] >= 0 else t + e[0]), oku(D + e[1] + ".ogg", e[3] if len(e) > 3 else "anull"), e[2]))
        if i == len(P) - 1: t += .2; K.append((T + t, bendir(False), .7)); t += 2.0
        t += c.get("sonra", 0); n = round(t * 24); f["sure"] = n / 24; T += f["sure"]
        if c.get("video"): f.update(video=c["video"], vbas=c.get("vbas", 0), vson=c["vson"])
        else: f["kare"] = c["kare"]
        z = c.get("kam", (1.0, 1.05, .5, .5)); f["kamera"] = [[0, z[0], z[2], z[3]], [f["sure"], z[1], *(z[4:6] if len(z) > 4 else z[2:4])]]; f["etki"] = c.get("etki", []); C.append(f)
        for k in ("kirp", "vurus"):
            if c.get(k): f[k] = c[k]
    if kaynak: UST.append(dict(tur="kaynak", metin=kaynak, bas=T - 4.5, bit=T - .3))
    F = dict(ad=ad, konusma=KON, ust=UST, cekimler=C); F.update(ayet=AY) if AY else None
    json.dump(F, open(f"{G}/film.json", "w"), ensure_ascii=False, indent=1)
    import tarz; h = tarz.denetle(F); print(ad, round(T, 1), "sn", len(C), "çekim", "| tarz:", h or "TAMAM"); [print(" ", c["ad"], c["sure"], round((c["vson"] - c["vbas"]) / c["sure"], 2) if c.get("video") else "") for c in C]
    if h: sys.exit(1)
    if yalniz_plan: return F
    N = int(T * SR); x = np.zeros(N + 5 * SR); [x.__setitem__(slice(int(t * SR), int(t * SR) + len(a)), x[int(t * SR):int(t * SR) + len(a)] + a * g) for t, a, g in K]; x = x[:N]; tt = np.arange(N) / SR
    adlar = {o[1][0] for o in ORT if isinstance(o[1], tuple)}; g = {a: [(0, 0.)] for a in adlar}; son = (None, 0.)
    for t, o, s in sorted(ORT, key=lambda q: q[0]):
        if isinstance(o, (int, float)): o = (son[0], 20 * np.log10(max(1e-6, son[1])) + o)
        for a in adlar: e = g[a][-1][1]; h_ = 10 ** (o[1] / 20) if o and o[0] == a else 0.; g[a] += [(max(t, g[a][-1][0]), e), (max(t, g[a][-1][0]) + s, h_)]
        if o: son = (o[0], 10 ** (o[1] / 20))
    for a in adlar: x += np.resize(ortam_oku(a), N) * np.interp(tt, [q[0] for q in g[a]], [q[1] for q in g[a]])
    k = int(.8 * SR); x[-k:] *= np.linspace(1, 0, k); x *= 10 ** ((-15 - lufs(x)) / 20)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "alimiter=limit=0.89:level=0", "-ac", "2", f"{G}/ses.wav"], input=x.astype(np.float32).tobytes(), check=True); print("ses", lufs(x))
    import canli; [akit(c, G) for c in C if c.get("video")]; json.dump(F, open(f"{G}/film-ak.json", "w"), ensure_ascii=False)
    canli.ciz(f"{G}/film-ak.json", G, f"{G}/sessiz.mp4"); subprocess.run([sys.executable, KOK + "/anime/bitir.py", f"{G}/sessiz.mp4", f"{G}/film.json", f"{G}/ses.wav", cikti], check=True)
