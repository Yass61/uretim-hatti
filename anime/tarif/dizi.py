"""Furkan bölümlerinin ortak kurgu motoru (30.12.2026; sinema.py'nin bölümden bağımsız hâli, TARZ.md §9).
python anime/tarif/dizi.py <bölüm: f02> <klip klasörü> <ses klasörü> <iş klasörü> <çıktı.mp4> [saniye ...: tek kare | parca i n]
Bölüm dosyası (anime/tarif/f02.py): AD, BOLUM, SIRADAKI, KAYNAK, P (sahneler), SOZ, EFEKT, ORTAM.
Sahne: ad, y (klip adı ya da kare.jpg), b/e (klip aralığı), s (süre), z (büyütme), ac/kapat (sn, karanlıktan/karanlığa), firtina ("ac"/"kapat"), toz, pus, cy, x (yatay kayma)."""
import importlib, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from furkan import KOK, SR, TIP, bendir, lufs, oku, ortam_oku, soz, D
sys.path[:0] = [KOK, KOK + "/blender"]
from PIL import Image, ImageDraw, ImageFilter
from birlestir import altyazilar
from kurgu import ALTIN, F_KLASIK, KREM, _golgeli, yazi
M = importlib.import_module(sys.argv[1]); V, S, G, C = sys.argv[2:6]; EK = sys.argv[6:]; W, H, F = 1080, 1920, 24; os.makedirs(G, exist_ok=True); KARE = f"{V}/../../kare/omer-kare/"
P = M.P; B = {}; t = 0; KL = getattr(M, "KLIP", {}); TE = getattr(M, "TEMPO", None)
for p in P:                                                       # klip gelmediyse karesi kodla canlanır; film durmaz
    if p.get("y") in KL and not os.path.exists(f"{V}/{p['y']}.mp4"): p["y"] = KL[p["y"]][0]; p.pop("e", None); p.pop("b", None); p.setdefault("z", (1, 1.14))
if getattr(M, "OTO", False):                                      # süreler sesten: cümleler arası boşluk tek nefeste okumanın kendi boşluğu (ses_bol.py zaman.json)
    import json; Z = json.load(open(f"{S}/zaman.json")); YS = []; son_ = None
    def kenar(y, ters):                                           # dosyanın başındaki/sonundaki sessizlik (sn)
        a = oku(f"{S}/{y}.mp3"); n = SR // 100; e = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); v = np.flatnonzero(e > e.max() * 10 ** (-34 / 20)); return (len(e) - 1 - v[-1] if ters else v[0]) / 100
    SIRA = [q[0] for q in M.SOZ]; BOS = {y: None if Z[y]["once"] is None else min(1.1, kenar(SIRA[i - 1], True) + kenar(y, False)) for i, y in enumerate(SIRA)}   # kelime zamanı değil, sesin kendi boşluğu
    for p in P:
        L = [q for q in M.SOZ if q[2][0] == p["ad"]]; u = 0
        for j, (y, tip, (sah, once), m) in enumerate(L):
            g = BOS[y]; g = None if g is None else max(.34, g)
            b = once if g is None else u + g if j else max(.14, g / 2) + p.get("on", 0); YS.append((y, tip, (sah, b), m)); u = b + len(soz(f"{S}/{y}.mp3", TE or TIP[tip][0], None if TE else -16)) / SR
        if L:
            i = SIRA.index(L[-1][0]); g = BOS[SIRA[i + 1]] if i + 1 < len(M.SOZ) else None
            p["s"] = round(max(u + (.7 if g is None else max(.16, g / 2)) + p.get("ek", 0), p.get("enaz", 0)) * F) / F
        if "e" in p and not p.get("enaz"): p["e"] = min(p["e"], p.get("b", 0) + p["s"])
    M.SOZ = YS; SU = {p["ad"]: p["s"] for p in P}; M.EFEKT = [(q[0], min(q[1], SU[q[0]] - .05), *q[2:]) for q in M.EFEKT]
    M.ORTAM = [(a_, d_, [(q, min(x_, SU[q] - .1) if q != "SON" else x_, g_) for q, x_, g_ in z_]) for a_, d_, z_ in M.ORTAM]
hr = sum(p["s"] for p in P if p.get("y") and not p["y"].endswith(".jpg")); hp = sum(p["s"] for p in P if p.get("y") and p["ad"] != "ayet")
EK or print(f"hareketli %{100 * hr / hp:.0f} (ölçü %80; duran: {[p['ad'] for p in P if p.get('y', '').endswith('.jpg') and p['ad'] != 'ayet']})")
for p in P: B[p["ad"]] = t; t += p["s"]
T = t; N = round(T * F); K = []; KON = []
for y, tip, (sah, once), m in M.SOZ:
    b = B[sah] + once; a = soz(f"{S}/{y}.mp3", TE or TIP[tip][0], None if TE else -16); K.append((b, a, 1)); KON.append(dict(ad="", metin=m.replace("|", " "), bol=m.split("|"), bas=b, bit=b + len(a) / SR)); EK or print(y, round(b, 2), round(b + len(a) / SR, 2))
for a, b in zip(KON, KON[1:]): assert b["bas"] > a["bit"] + .15, (a["metin"], b["metin"])
AY = None; TL = getattr(M, "TILAVET", None)
if TL:                                                            # (sahne, once, ses, sure, ayet, meal, yer): bir kez, bütün, altında hiçbir ses yok
    from kurgu import ayet_oku
    ta = oku(f"{S}/{TL[2]}.mp3"); ta = ta * 10 ** ((-17 - lufs(ta)) / 20); tb = B[TL[0]] + TL[1]; K.append((tb, ta, 1)); te = tb + len(ta) / SR; AY = dict(arapca=ayet_oku(TL[3], TL[4])["arapca"], meal=TL[5], bas=tb - .3, bit=te + .7, yer=TL[6])
    assert all(q["bit"] < tb - 1.5 or q["bas"] > te + 1.4 for q in KON), "tilavetin çevresi boş kalmalı"; EK or print("tilavet", round(tb, 2), round(te, 2))
EK or print({k: round(v, 2) for k, v in B.items()}, round(T, 2))
r = np.random.default_rng(5)
def gurultu(h, w, ok): a = sum(cv2.resize(r.random((max(2, h // o), max(2, w // o))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * g for o, g in ok); a -= a.min(); return a / a.max()
KUM = gurultu(H, W * 5, [(420, 1), (170, .6), (60, .3), (22, .14)]); INCE = cv2.GaussianBlur(r.random((H, W * 3)).astype(np.float32), (61, 3), 0); INCE = np.clip((INCE - INCE.mean()) / INCE.std(), -2, 2)
X = np.linspace(0, 1, W, dtype=np.float32)[None]; Y = np.linspace(0, 1, H, dtype=np.float32)[:, None]; RENK = np.array([92, 142, 190], np.float32)
VIN = (1 - .30 * np.clip(((X - .5) / .62) ** 2 + ((Y - .5) / .66) ** 2 - .35, 0, 1))[..., None]; TOZ = [(r.random(), r.random(), r.uniform(.01, .05), r.uniform(1.2, 5), r.uniform(.2, .9)) for _ in range(90)]
def yum(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def firtina(im, u, t, kapan):
    k = int(t * W * 2.4) % (W * 4); d = KUM[:, W * 4 - k:W * 5 - k]; k2 = int(t * W * 3.3) % (W * 2); ic = INCE[:, W * 2 - k2:W * 3 - k2]
    on = (u * 2.5 - X * .9 - .35 + (d - .5) * 1.3) if kapan else ((1 - u) * 2.5 + X * .6 - .75 + (d - .5) * 1.3); m = np.clip(on * 1.1, 0, 1); m = (m * m * (3 - 2 * m))[..., None]
    return im * (1 - m) + RENK * (.66 + .5 * d + .016 * ic)[..., None] * m
def toz(im, t, g):
    L = np.zeros((H // 2, W // 2), np.float32)
    for x, y, h_, c_, p in TOZ: cv2.circle(L, (int(((x + t * h_ * 2.2) % 1) * W / 2), int(((y - t * h_ + .01 * np.sin(t * 2 + x * 9)) % 1) * H / 2)), max(1, int(c_ / 2)), float(p * (.6 + .4 * np.sin(t * 3 + y * 20))), -1, cv2.LINE_AA)
    L = cv2.resize(L + cv2.GaussianBlur(L, (0, 0), 5) * 1.5, (W, H)); return im + L[..., None] * np.array([90, 160, 225]) * g
klip = {}
def al(p, i):
    ad, y, s = p["ad"], p["y"], p["s"]; z0, z1 = p.get("z", (1, 1)); u = i / (s * F); cy = p.get("cy", .5); x0, x1 = p.get("x", (.5, .5))
    if ad not in klip:
        klip.clear()
        if y.endswith(".jpg"): klip[ad] = cv2.imread(KARE + y).astype(np.float32); assert klip[ad].shape[1] >= 1080
        else:
            b, e = p.get("b", 0), p["e"]; q = (e - b) / s; f = f"setpts=(PTS-STARTPTS)/{q:.5f}" + (",minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" if q < .97 else ",fps=24") + ",scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=1"
            o = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(b), "-t", str(e - b), "-i", f"{V}/{y}.mp4", "-an", "-vf", f, "-t", str(s + .1), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout; klip[ad] = np.frombuffer(o, np.uint8).reshape(-1, H, W, 3)
    q = klip[ad]; duran = q.ndim == 3; q = q if duran else q[min(i, len(q) - 1)]; h, w = q.shape[:2]; v = u * u * (3 - 2 * u) * .5 + u * .5; cy = cy[0] + (cy[1] - cy[0]) * v if isinstance(cy, tuple) else cy; z = (z0 + (z1 - z0) * v) * W / w; cx = x0 + (x1 - x0) * v
    tx = min(0, max(W - z * w, W / 2 - z * w * cx)); ty = min(0, max(H - z * h, H * cy - z * h * cy))
    a = q.astype(np.float32) if z == 1 else cv2.warpAffine(q, np.array([[z, 0, tx], [0, z, ty]]), (W, H), flags=cv2.INTER_CUBIC if z > .85 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if p.get("pus"):
        g, hz, renk = p["pus"]; k = int(i / F * W * hz) % (W * 4); m = np.clip(KUM[:, k:k + W] - .52, 0, 1)[..., None] * g * 2.2 * np.clip(1.25 - np.abs(Y - .58) * 2.2, 0, 1)[..., None]; a = a * (1 - m) + np.array(renk, np.float32) * m
    if p.get("ton"): d, kr = p["ton"]; a = (a * d + a.mean(2, keepdims=True) * (1 - d)) * np.array(kr, np.float32)   # doygunluk, renk çarpanı (BGR)
    return a + (a - cv2.GaussianBlur(a, (0, 0), 1.6)) * .33
KA, SO = B["kart"], B["son"]; KS = next(p["s"] for p in P if p["ad"] == "kart"); HK = KS < 2.5   # kısa kart: hızlı açılış
YAZ = []
for y, b, e, u in altyazilar(dict(konusma=KON, ust=[dict(tur="baslik", metin=f"{M.AD}\n{M.BOLUM}", bas=KA + .25, bit=KA + KS - .12), dict(tur="kaynak", metin=M.KAYNAK, bas=SO + .8, bit=T - .4)], **(dict(ayet=AY) if AY else {})), G):
    im = Image.open(y)
    if "alt" in y: a = im.getchannel("A").filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(215, int(v * 1.15))); z = Image.new("RGBA", im.size, (6, 8, 18, 0)); z.putalpha(a); im = Image.alpha_composite(z, im)
    YAZ.append((np.asarray(im).astype(np.float32), b, e, u, "ust0" in y))
_a = Image.new("RGBA", (W, 900), (0, 0, 0, 0)); _d = ImageDraw.Draw(_a); _d.text((540, 150), "\u2009".join(M.AD), font=yazi(F_KLASIK, 150), fill=ALTIN, anchor="mm"); _d.text((540, 330), "Sıradaki bölüm", font=yazi(F_KLASIK, 44), fill=KREM, anchor="mm")
_d.text((540, 410), M.SIRADAKI, font=yazi(F_KLASIK, 72), fill=KREM, anchor="mm"); _d.line((420, 520, 660, 520), fill=ALTIN, width=2); _d.text((540, 620), "Devamı için takip et", font=yazi(F_KLASIK, 60), fill=ALTIN, anchor="mm"); _d.text((540, 710), "Zâviye", font=yazi(F_KLASIK, 50), fill=KREM, anchor="mm")
if getattr(M, "KUNYE", ""): _d.text((540, 800), M.KUNYE, font=yazi(F_KLASIK, 34), fill=KREM, anchor="mm")   # tilavet künyesi bitiş kartında
YAZ.append((np.asarray(_golgeli(_golgeli(_a))).astype(np.float32), SO + .55, T - .25, 480, True))
def kare(n):
    t = n / F; p = next(q for q in reversed(P) if B[q["ad"]] <= t + 1e-6); ad = p["ad"]; s = t - B[ad]; i = round(s * F); kal = p["s"] - s
    if ad in ("son", "kart"):
        hk = HK and ad == "kart"; g = yum((s - (.1 if hk else .35)) / (.35 if hk else .8)) * (1 - yum((s - p["s"] + (.35 if hk else .55)) / (.3 if hk else .45))); d = KUM[:, int(s * 50):int(s * 50) + W]; im = toz(np.clip(d - .38, 0, 1)[..., None] * np.array([18, 48, 86], np.float32) * g, s, .9 * g)
    else:
        im = al(p, i); im = toz(im, t, p.get("toz", .28)); im = im + np.clip(cv2.GaussianBlur(cv2.resize(im, (270, 480)), (0, 0), 7) - 150, 0, 255).repeat(4, 0).repeat(4, 1) * p.get("isik", .20)
        if p.get("ac"): im = im * yum(s / p["ac"])
        if p.get("kapat"): im = im * (1 - yum(1 - kal / p["kapat"])) if kal < p["kapat"] else im
        fi = p.get("firtina", "")
        if "ac" in fi.split() and s < 1.25: im = firtina(im, s / 1.25, t, False)
        if "kapat" in fi.split() and kal < 1.15: im = firtina(im, 1 - kal / 1.15, t, True)
    im = im * VIN
    for a, b, e, u, bas in YAZ:
        if (b if b > .6 else 0) <= t < e:                       # ilk söz ilk karede tam okunur (akıştaki kapak)
            q = a; o = min(1, (t - b) / .12 if b > .6 else 1, (e - t) / .1)
            if bas: v = yum((t - b) / (.4 if HK and t < SO else .8)); o = v * yum((e - t) / .35); q = cv2.GaussianBlur(a, (0, 0), 1 + 26 * (1 - v)) if v < 1 else a
            h = q.shape[0]; al_ = q[..., 3:4] / 255 * o; im[u:u + h] = im[u:u + h] * (1 - al_) + q[..., 2::-1] * al_
    return np.clip(im + np.random.default_rng(n).normal(0, 2.2, (H // 2, W // 2)).repeat(2, 0).repeat(2, 1)[..., None], 0, 255).astype(np.uint8)
if EK and EK[0] != "parca":
    for q in EK: cv2.imwrite(f"{G}/k_{float(q):05.2f}.jpg", kare(round(float(q) * F)))
    sys.exit()
if EK:
    i_, n_ = int(EK[1]), int(EK[2]); a_, b_ = N * i_ // n_, N * (i_ + 1) // n_
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "20", "-maxrate", "6M", "-bufsize", "12M", "-preset", "medium", "-pix_fmt", "yuv420p", f"{G}/p{i_}.mp4"], stdin=subprocess.PIPE)
    for n in range(a_, b_): p.stdin.write(kare(n).tobytes())
    p.stdin.close(); assert p.wait() == 0; sys.exit()
# --- ses ---
def ek(t_, a, db): K.append((t_, a / max(1e-6, np.abs(a).max()), 10 ** (db / 20)))
def gumbur(sn, af="lowpass=f=800"): return np.resize(oku(D + "gumbur.ogg", af), int(sn * SR)) * np.linspace(0, 1, int(sn * SR)) ** 2.4
def tahta(f0=950, tohum=1):                                       # iki ağaç çubuğun birbirine değmesi: kısa, kuru
    n = int(.16 * SR); z = np.arange(n) / SR; q = np.random.default_rng(tohum); return sum(g * np.sin(2 * np.pi * f0 * k * z + p) * np.exp(-z * d) for k, g, d, p in ((1, 1, 55, 0), (2.72, .6, 80, 1), (5.1, .3, 120, 2))) + .35 * q.standard_normal(n) * np.exp(-z * 260)
def kumf(): f_ = np.random.default_rng(2).standard_normal(int(3.2 * SR)); q = np.fft.rfftfreq(len(f_), 1 / SR); f_ = np.fft.irfft(np.fft.rfft(f_) * np.exp(-((np.log(q + 1) - np.log(700)) / .9) ** 2), len(f_)); z = np.arange(len(f_)) / SR; return f_ * np.interp(z, [0, 1.4, 1.7, 3.2], [0, 1, .9, 0]) ** 1.6
for sah, sn, ne, db, *k in M.EFEKT:
    t_ = B[sah] + sn; a = bendir() if ne == "bendir" else bendir(False) if ne == "bendir_kuru" else gumbur(*k) if ne == "gumbur" else tahta(*k) if ne == "tahta" else kumf() if ne == "kum" else oku(D + ne + ".ogg", *(k or ["anull"])); ek(t_, a, db)
ek(KA - .02, oku(D + "gum_genis.ogg", "lowpass=f=2500"), -3); ek(KA + (.25 if HK else .55), bendir(), -4); ek(SO - .02, oku(D + "gum_genis.ogg", "lowpass=f=2500"), -2); ek(SO + .6, bendir(), -5)
m_ = int(T * SR); x = np.zeros(m_ + 8 * SR)
for b, a, h in K: j = max(0, int(b * SR)); x[j:j + len(a)] += a[:len(x) - j] * h
x = x[:m_]; tt = np.arange(m_) / SR
def ugultu(): f_ = np.random.default_rng(9).standard_normal(24 * SR); q = np.fft.rfftfreq(len(f_), 1 / SR); f_ = np.fft.irfft(np.fft.rfft(f_) * np.exp(-((np.log(q + 1) - np.log(95)) / .32) ** 2), len(f_)); return f_ / np.sqrt(np.mean(f_ ** 2)) * 10 ** (-16 / 20)   # sessizliğin altında çok hafif, alçak uğultu
for ad, db, z in M.ORTAM: z = [(B[q] + s if q != "SON" else T, g) for q, s, g in z]; assert all(b[0] >= a[0] for a, b in zip(z, z[1:])), ad; x += np.resize(ugultu() if ad == "ugultu" else ortam_oku(ad), m_) * 10 ** (db / 20) * np.interp(tt, [a for a, _ in z], [b for _, b in z])
x[-SR // 2:] *= np.linspace(1, 0, SR // 2); x *= 10 ** ((-15 - lufs(x)) / 20)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "alimiter=limit=0.8:attack=4:release=60:level=0:latency=1", "-ac", "2", f"{G}/ses.wav"], input=x.astype(np.float32).tobytes(), check=True)
n_ = int(os.environ.get("PARCA_HAZIR", 0)) or min(8, os.cpu_count() or 2)   # PARCA_HAZIR=n: parçalar önceden çizildi (yavaş makinede adım adım)
if not os.environ.get("PARCA_HAZIR"): q = [subprocess.Popen([sys.executable, *sys.argv, "parca", str(i), str(n_)], stdout=subprocess.DEVNULL) for i in range(n_)]; assert not any([z.wait() for z in q])
open(f"{G}/parca.txt", "w").write("".join(f"file '{os.path.abspath(G)}/p{i}.mp4'\n" for i in range(n_)))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{G}/parca.txt", "-i", f"{G}/ses.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{T:.3f}", "-movflags", "+faststart", C], check=True); print("bitti", C)
