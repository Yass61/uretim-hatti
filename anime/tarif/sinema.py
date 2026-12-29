"""Furkan 1, sinema kurgusu (29.12.2026, TARZ.md §9): eşya zinciri, perdeli geçiş, kum fırtınası, ön plan derinliği, ölçek sıçraması.
python anime/tarif/sinema.py <klip klasörü> <ses klasörü> <iş klasörü> <çıktı.mp4> [saniye ...: tek kare | parca i n]   Kareler: <klip klasörü>/../../kare/omer-kare"""
import json, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from furkan import KOK, SR, TIP, bendir, lufs, oku, ortam_oku, soz, D
sys.path[:0] = [KOK, KOK + "/blender"]
from PIL import Image, ImageFilter
V, S, G, C = sys.argv[1:5]; W, H, F = 1080, 1920, 24; os.makedirs(G, exist_ok=True)
# ad, klip, klip başı, klip sonu, süre, büyütme (başta, sonda)
P = [("kaldir", "gg01", .08, 1.25, 1.8, 1.0, 1.06), ("tasi", "gg02b", 1.25, 4.0, 2.75, 1.0, 1.0), ("indir", "gg03b", .9, 4.0, 3.0, 1.0, 1.0),
     ("kart", None, 0, 0, 3.0, 1, 1), ("tepeden", "gg04", 0, 4, 4.4, 1.0, 1.0), ("el", "gg05", 0, 4, 4.2, 1.0, 1.0),
     ("umeyye", "gg06", 0, 4, 4.2, 1.0, 1.0), ("golge", "gg07", 0, 4, 4.6, 1.0, 1.03), ("ehad", "gg08b", .55, 4, 6.9, 1.0, 1.08),
     ("azdi", "gg10", 0, 2.6, 4.7, 1.0, 1.0), ("indi", "gk11.jpg", 0, 0, 11.6, 1.0, 1.09), ("soru", "gg12", 0, 4, 6.2, 1.0, 1.0), ("bos", "gk13.jpg", 0, 0, 7.7, 1.10, 1.0),
     ("hicret", "gg09", 0, 4, 6.4, 1.0, 1.0), ("cevapsiz", "gk14.jpg", 0, 0, 3.8, 1.0, 1.08), ("yol", "gg15", 0, 4, 5.2, 1.0, 1.0), ("esik", "gk16b.jpg", 0, 0, 12.0, 1.0, 1.13), ("son", None, 0, 0, 6.6, 1, 1)]
B = {}; t = 0
for p in P: B[p[0]] = t; t += p[4]
T = t; N = round(T * F)
SOZ = [("b1", "acilis", B["kaldir"] + .75, "Öğle sıcağında, göğsüne|kocaman bir kaya koydular."), ("b2", "duz", B["tepeden"] + .7, "Mekke’de, kızgın kumun|üzerinde yatan Bilâl’di (r.a.)."),
       ("b3", "dusman", B["umeyye"] + .55, "Başında Ümeyye bin Halef duruyordu:|“Ölünceye ya da|dininden dönünceye kadar|böyle kalacaksın.”"),
       ("b4", "sahabe", B["ehad"] + .15, "Bilâl’in tek cevabı vardı:|“Ehad. Ehad.”|Allah birdir."), ("b5", "duz", B["azdi"] + .7, "Müslümanlar azdı|ve güçsüzdü."), ("b6", "duz", B["indi"] + .5, "O yıllarda Mekke’de|bir âyet indi:"),
       ("b7", "sahabe", B["soru"] + .6, "Rivayete göre|Hz. Ömer (r.a.) duydu,|kendi kendine sordu:|“Hangi topluluk?”"), ("b8", "duz", B["bos"] + 2.1, "Karşılarında bir ordu yoktu.|Kendilerinin de|ordusu yoktu."),
       ("b9", "duz", B["hicret"] + 1.0, "Yıllar geçti.|Müslümanlar|Medine’ye göç etti."), ("b10", "duz", B["cevapsiz"] + .5, "Soru cevapsız kaldı."), ("b11", "merak", B["yol"] + .7, "Bir gün Bedir yolu göründü."), ("b12", "merak", B["esik"] + .5, "Bir evde baba ile oğul,|o yol için kura çekecekti."), ("b13", "acilis", B["esik"] + 6.5, "O kurayı kazanan,|bu eve bir daha dönmeyecekti."), ("b14", "duz", B["son"] + 1.3, "Furkan dizisinin|ilk bölümünü izlediniz.|Devamı için takip edin.")]
K = []; KON = []
for y, tip, b, m in SOZ:
    a = soz(f"{S}/{y}.mp3", TIP[tip][0]); K.append((b, a, 1)); y == "b14" or KON.append(dict(ad="", metin=m.replace("|", " "), bol=m.split("|"), bas=b, bit=b + len(a) / SR)); print(y, round(b, 2), round(b + len(a) / SR, 2))
TB = B["indi"] + 5.0; ta = oku(f"{S}/t5445.mp3"); ta = ta * 10 ** ((-17 - lufs(ta)) / 20); K.append((TB, ta, 1)); print("tilavet", round(TB, 2), round(TB + len(ta) / SR, 2), "sahne sonu", B["soru"])
print({k: round(v, 2) for k, v in B.items()}, round(T, 2))
r = np.random.default_rng(5)
def gurultu(h, w, ok):                                          # yumuşak, çok ölçekli doku
    a = sum(cv2.resize(r.random((max(2, h // o), max(2, w // o))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * g for o, g in ok); a -= a.min(); return a / a.max()
KUM = gurultu(H, W * 5, [(420, 1), (170, .6), (60, .3), (22, .14)]); INCE = cv2.GaussianBlur(r.random((H, W * 3)).astype(np.float32), (61, 3), 0); INCE = np.clip((INCE - INCE.mean()) / INCE.std(), -2, 2)
X = np.linspace(0, 1, W, dtype=np.float32)[None]; Y = np.linspace(0, 1, H, dtype=np.float32)[:, None]; RENK = np.array([92, 142, 190], np.float32)   # BGR
VIN = (1 - .30 * np.clip(((X - .5) / .62) ** 2 + ((Y - .5) / .66) ** 2 - .35, 0, 1))[..., None]; TOZ = [(r.random(), r.random(), r.uniform(.01, .05), r.uniform(1.2, 5), r.uniform(.2, .9)) for _ in range(90)]
def yum(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def firtina(im, u, t, kapan):                                    # u 0→1; kapan: örter, değilse açılır
    k = int(t * W * 2.4) % (W * 4); d = KUM[:, W * 4 - k:W * 5 - k] if k else KUM[:, W * 4:]; k2 = int(t * W * 3.3) % (W * 2); ic = INCE[:, W * 2 - k2:W * 3 - k2] if k2 else INCE[:, W * 2:]
    on = (u * 2.5 - X * .9 - .35 + (d - .5) * 1.3) if kapan else ((1 - u) * 2.5 + X * .6 - .75 + (d - .5) * 1.3); m = np.clip(on * 1.1, 0, 1); m = (m * m * (3 - 2 * m))[..., None]
    ren = RENK * (.66 + .5 * d + .016 * ic)[..., None]; return im * (1 - m) + ren * m
def toz(im, t, g):
    L = np.zeros((H // 2, W // 2), np.float32)
    for x, y, h_, c_, p in TOZ: cv2.circle(L, (int(((x + t * h_ * 2.2) % 1) * W / 2), int(((y - t * h_ + .01 * np.sin(t * 2 + x * 9)) % 1) * H / 2)), max(1, int(c_ / 2)), float(p * (.6 + .4 * np.sin(t * 3 + y * 20))), -1, cv2.LINE_AA)
    L = cv2.resize(L + cv2.GaussianBlur(L, (0, 0), 5) * 1.5, (W, H)); return im + L[..., None] * np.array([90, 160, 225]) * g
klip = {}
def al(p, i):
    ad, y, b, e, s, z0, z1 = p
    if y.endswith(".jpg"):                                       # duran kare: kodla yakınlaşma + sürüklenen pus
        if ad not in klip: klip.clear(); q = cv2.imread(f"{V}/../../kare/omer-kare/{y}").astype(np.float32); klip[ad] = q; assert q.shape[1] >= 1080
        q = klip[ad]
        if ad == "esik" and i / F > 6.6:                             # iki gölgeden biri silinir
            if "gk17" not in klip: klip["gk17"] = cv2.resize(cv2.imread(f"{V}/../../kare/omer-kare/gk17.jpg"), q.shape[1::-1], interpolation=cv2.INTER_CUBIC).astype(np.float32)
            m_ = min(1, (i / F - 6.6) / 2.6); m_ = m_ * m_ * (3 - 2 * m_); q = q * (1 - m_) + klip["gk17"] * m_
        u = i / (s * F); z = (z0 + (z1 - z0) * (u * u * (3 - 2 * u) * .5 + u * .5)) * W / q.shape[1]; h, w = q.shape[:2]; cy = {"indi": .46, "esik": .40}.get(ad, .5)
        a = cv2.warpAffine(q, np.array([[z, 0, W / 2 - z * w / 2], [0, z, H * cy - z * h * cy]]), (W, H), flags=cv2.INTER_CUBIC if z > .85 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); g = {"bos": .34, "cevapsiz": .30, "indi": .10, "esik": .10}[ad]
        k = int(i / F * W * {"bos": .30, "cevapsiz": .34}.get(ad, .06)); m = np.clip(KUM[:, k:k + W] - .52, 0, 1)[..., None] * g * 2.2 * np.clip(1.25 - np.abs(Y - .58) * 2.2, 0, 1)[..., None]
        a = a * (1 - m) + (np.array([110, 84, 60], np.float32) if ad == "indi" else np.array([128, 172, 208], np.float32)) * m; return a + (a - cv2.GaussianBlur(a, (0, 0), 1.6)) * .3
    if ad not in klip:
        klip.clear(); q = (e - b) / s; f = f"setpts=(PTS-STARTPTS)/{q:.5f}" + (",minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" if q < .97 else ",fps=24") + ",scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=1"
        o = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(b), "-t", str(e - b), "-i", f"{V}/{y}.mp4", "-an", "-vf", f, "-t", str(s + .1), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout; klip[ad] = np.frombuffer(o, np.uint8).reshape(-1, H, W, 3)
    a = klip[ad][min(i, len(klip[ad]) - 1)]; z = z0 + (z1 - z0) * yum(i / (s * F))
    if z > 1.001: a = cv2.warpAffine(a, np.array([[z, 0, W / 2 * (1 - z)], [0, z, H * .45 * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC)
    a = a.astype(np.float32); return a + (a - cv2.GaussianBlur(a, (0, 0), 1.6)) * .35
from birlestir import altyazilar
from kurgu import ayet_oku
A = altyazilar(dict(konusma=KON, ust=[dict(tur="baslik", metin="FURKAN\n1. Bölüm · Hangi Topluluk?", bas=B["kart"] + .5, bit=B["tepeden"] - .15), dict(tur="kaynak", metin="Kaynak: İbn Hişâm · Taberî · İbn Sa’d", bas=B["son"] + .8, bit=T - .5)], ayet=dict(arapca=ayet_oku(54, 45)["arapca"], meal="O topluluk bozulacak, arkalarını dönüp kaçacaklar. (Kamer, 45)", bas=TB - .3, bit=B["soru"] - .5, yer=230)), G); YAZ = []
for y, b, e, u in A:
    im = Image.open(y)
    if "alt" in y: a = im.getchannel("A").filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(215, int(v * 1.15))); z = Image.new("RGBA", im.size, (6, 8, 18, 0)); z.putalpha(a); im = Image.alpha_composite(z, im)
    YAZ.append((np.asarray(im).astype(np.float32), b, e, u, "ust0" in y, "ayet" in y))
# bitiş kartı: dizinin adı, sıradaki bölüm, takip çağrısı (Yasin, 29.12.2026)
from PIL import ImageDraw
from kurgu import ALTIN, F_KLASIK, KREM, _golgeli, yazi
_a = Image.new("RGBA", (W, 900), (0, 0, 0, 0)); _d = ImageDraw.Draw(_a); _d.text((540, 150), "\u2009".join("FURKAN"), font=yazi(F_KLASIK, 150), fill=ALTIN, anchor="mm"); _d.text((540, 330), "Sıradaki bölüm", font=yazi(F_KLASIK, 44), fill=KREM, anchor="mm")
_d.text((540, 410), "2. Bölüm · Kura", font=yazi(F_KLASIK, 72), fill=KREM, anchor="mm"); _d.line((420, 520, 660, 520), fill=ALTIN, width=2); _d.text((540, 620), "Devamı için takip et", font=yazi(F_KLASIK, 60), fill=ALTIN, anchor="mm"); _d.text((540, 710), "Zâviye", font=yazi(F_KLASIK, 50), fill=KREM, anchor="mm")
YAZ.append((np.asarray(_golgeli(_golgeli(_a))).astype(np.float32), B["son"] + .55, T - .25, 480, True, False))
def kare(n):
    t = n / F; p = next(q for q in reversed(P) if B[q[0]] <= t + 1e-6); ad = p[0]; i = round((t - B[ad]) * F); s = t - B[ad]; kal = p[4] - s
    if ad == "son": d = KUM[:, int(s * 40):int(s * 40) + W]; g = yum((s - .4) / .8) * (1 - yum((s - 6.0) / .5)); im = toz((np.clip(d - .38, 0, 1))[..., None] * np.array([18, 48, 86], np.float32) * g, s, .9 * g)
    elif ad == "kart":                                             # siyahtan, kayanın karanlığından doğan kart
        d = KUM[:, int(s * 60):int(s * 60) + W]; im = (np.clip(d - .38, 0, 1) * 1.0)[..., None] * np.array([18, 48, 86], np.float32) * yum((s - .35) / .9) * (1 - yum((s - 2.6) / .4)); im = toz(im, s, .9 * yum((s - .3) / .5) * (1 - yum((s - 2.6) / .4)))
    else:
        im = al(p, i)
        if ad != "indir": im = toz(im, t, .30)
        im = im + np.clip(cv2.GaussianBlur(cv2.resize(im, (270, 480)), (0, 0), 7) - 150, 0, 255).repeat(4, 0).repeat(4, 1) * .22   # sıcak ışık taşması
    if ad == "tasi" and kal < .34:                               # etek perdesi: kumaşın karanlığı kareyi kapatır
        u = 1 - kal / .34; m = np.clip((X - (1.0 - 1.35 * u) + .10 * np.sin(Y * 5 + 1)) * 5, 0, 1)[..., None]; im = im * (1 - m) + np.array([24, 18, 12]) * m
    if ad == "indir": im = im * (1 - yum((s - 2.65) / .3))
    if ad == "tepeden": im = im * yum(s / .55)
    if ad == "el" and kal < .25: im = im * (1 - .8 * yum(1 - kal / .25))
    if ad == "umeyye": im = im * (.2 + .8 * yum(s / .3))
    if ad == "ehad" and kal < .5: im = im * (1 - yum(1 - kal / .5))
    if ad == "azdi": im = im * yum(s / .4) * (1 - yum((s - 4.1) / .6))
    if ad == "indi": im = im * yum(s / 1.0) * (1 - .9 * yum((s - 11.0) / .6))
    if ad == "soru": im = im * (.1 + .9 * yum(s / .5))
    if ad == "bos" and kal < 1.15: im = firtina(im, 1 - kal / 1.15, t, True)
    if ad == "yol": im = im * yum(s / .6)
    if ad == "esik": im = im * (.15 + .85 * yum(s / .5)) 
    if ad == "hicret":
        if s < 1.25: im = firtina(im, s / 1.25, t, False)
        im = im
    im = im * VIN
    for a, b, e, u, bas, ay in YAZ:
        if b <= t < e:
            q = a; o = min(1, (t - b) / (.8 if ay else .12), (e - t) / (.6 if ay else .1))
            if bas: v = yum((t - b) / .8); o = v * yum((e - t) / .35); q = cv2.GaussianBlur(a, (0, 0), 1 + 26 * (1 - v)) if v < 1 else a
            h = q.shape[0]; al_ = q[..., 3:4] / 255 * o; im[u:u + h] = im[u:u + h] * (1 - al_) + q[..., 2::-1] * al_
    return np.clip(im + r.normal(0, 2.2, (H // 2, W // 2)).repeat(2, 0).repeat(2, 1)[..., None], 0, 255).astype(np.uint8)
if len(sys.argv) > 5 and sys.argv[5] != "parca":
    for q in sys.argv[5:]: cv2.imwrite(f"{G}/k_{float(q):05.2f}.jpg", kare(round(float(q) * F)))
    sys.exit()
# --- ses ---
def e(ad, af="anull"): return oku(D + ad + ".ogg", af)
def ek(t_, a, db): K.append((t_, a / max(1e-6, np.abs(a).max()), 10 ** (db / 20)))
k_ = B["kart"]
for q, d in ((.35, -13), (1.05, -13), (1.8, -10), (2.75, -9)): ek(q, e("adim_agir", "lowpass=f=1800"), d)
for q in (.02,): ek(q, bendir(False), -9)
ek(B["tasi"], bendir(False), -8); ek(B["indir"], bendir(False), -6); ek(B["tasi"] + 2.25, e("savur", "lowpass=f=1500"), -10); ek(1.0, e("gicirti", "asetrate=30000,lowpass=f=1200"), -19)
g = e("gumbur", "lowpass=f=900"); n = int(2.7 * SR); g = np.resize(g, n) * np.linspace(0, 1, n) ** 2.4; ek(k_ - 2.75, g, -7)            # kaya yaklaşır
ek(k_ - .05, e("gum_genis", "lowpass=f=2500"), -2); ek(k_ + .55, bendir(), -4)
ek(B["el"] + 1.3, e("adim_cakil", "lowpass=f=3500"), -17); ek(B["el"] + 3.35, e("savur2", "lowpass=f=1300"), -10); ek(B["umeyye"] + .1, e("kumas"), -15); ek(B["umeyye"] + 2.5, e("adim_agir", "lowpass=f=1200"), -8)
f_ = np.random.default_rng(2).standard_normal(int(3.2 * SR)); q = np.fft.rfftfreq(len(f_), 1 / SR); f_ = np.fft.irfft(np.fft.rfft(f_) * np.exp(-((np.log(q + 1) - np.log(700)) / .9) ** 2), len(f_)); z = np.arange(len(f_)) / SR; ek(B["hicret"] - 1.5, f_ * np.interp(z, [0, 1.4, 1.7, 3.2], [0, 1, .9, 0]) ** 1.6, -9)   # kum fırtınası
ek(B["cevapsiz"] + .02, e("ruzgar_acik", "atrim=0:3,lowpass=f=1500"), -22); ek(B["yol"] + .1, bendir(False), -10); ek(B["esik"] + 6.5, bendir(False), -9); g = e("gumbur", "lowpass=f=700"); g = np.resize(g, int(2.2 * SR)) * np.linspace(0, 1, int(2.2 * SR)) ** 2.4; ek(B["son"] - 2.2, g, -11); ek(B["son"] - .02, e("gum_genis", "lowpass=f=2500"), -2); ek(B["son"] + .6, bendir(), -5); ek(B["soru"] + 6.0, e("ruzgar_acik", "atrim=0:3,highpass=f=300"), -19)
M = int(T * SR); x = np.zeros(M + 6 * SR)
for b, a, h in K: j = max(0, int(b * SR)); x[j:j + len(a)] += a[:len(x) - j] * h
x = x[:M]; tt = np.arange(M) / SR; ru = np.resize(ortam_oku("ruzgar"), M); si = np.resize(ortam_oku("sicak"), M)
def zarf(q): return np.interp(tt, [a for a, _ in q], [b for _, b in q])
x += si * 10 ** (-20 / 20) * zarf([(0, 0), (.4, 1), (k_ - .1, 1), (k_ + .02, 0), (B["tepeden"], 0), (B["tepeden"] + .8, 1), (B["ehad"], 1), (B["ehad"] + 1.2, .45), (B["azdi"], .3), (B["azdi"] + .6, .9), (B["indi"] - .5, .8), (B["indi"] + .3, 0), (T, 0)])
x += ru * 10 ** (-19 / 20) * zarf([(0, .25), (k_, .25), (k_ + .5, .7), (B["tepeden"] + 1, .25), (B["indi"], .3), (B["indi"] + 1, .6), (TB - 1.7, .6), (TB - .7, 0), (B["soru"] - .1, 0), (B["soru"] + .7, .55), (B["bos"], .8), (B["hicret"], 1), (B["cevapsiz"], .8), (B["yol"], .7), (B["esik"], .35), (B["son"] - .1, .3), (B["son"], 0), (T, 0)])
if len(sys.argv) <= 5:
    x[-SR // 2:] *= np.linspace(1, 0, SR // 2); x *= 10 ** ((-15 - lufs(x)) / 20)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "alimiter=limit=0.89:level=0", "-ac", "2", f"{G}/ses.wav"], input=x.astype(np.float32).tobytes(), check=True)
    n_ = min(8, os.cpu_count() or 2); q = [subprocess.Popen([sys.executable, *sys.argv, "parca", str(i), str(n_)], stdout=subprocess.DEVNULL) for i in range(n_)]; assert not any(z.wait() for z in q)
    open(f"{G}/parca.txt", "w").write("".join(f"file '{G}/p{i}.mp4'\n" for i in range(n_)))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{G}/parca.txt", "-i", f"{G}/ses.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{T:.3f}", "-movflags", "+faststart", C], check=True); print("bitti", C); sys.exit()
i_, n_ = int(sys.argv[6]), int(sys.argv[7]); a_, b_ = N * i_ // n_, N * (i_ + 1) // n_
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "20", "-maxrate", "6M", "-bufsize", "12M", "-preset", "medium", "-pix_fmt", "yuv420p", f"{G}/p{i_}.mp4"], stdin=subprocess.PIPE)
for n in range(a_, b_): p.stdin.write(kare(n).tobytes())
p.stdin.close(); assert p.wait() == 0
