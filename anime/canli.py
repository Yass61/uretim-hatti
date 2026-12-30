"""Çizilmiş kareyi kodla canlandırır: sabit kamera, karede tek canlı öğe. Video modeli kullanılmaz.
Çekim = {kare, sure, etki: [...]}; ölçüler görüntü genişliği/yüksekliğine oranlı (0-1), zaman saniye.
Etkiler:
  it      yumuşak kukla bükmesi: yer, yari [rx, ry], yol [[t, dx, dy, derece, ölçek]]
  kes     kişi/nesne arka plandan kesilir ve tek başına oynar: cokgen [[x, y]...] (kabaca çevresi), mil, yol; arkası doldurulur
  kumas   gezen dalga: yer, yari, guc, hiz, yon
  alev    sıcak bölgelerin titremesi: guc, (yer, yari)
  isik    bir bölgenin ışığı zamanla: yer, yari, renk, yol [[t, güç]]
  golge   bir bölge kararır: yer, yari, yol [[t, güç]]
  pirilti çizgi boyunca kayan yansıma: a, b, bas, sure, en, guc
  toz     süzülen tozlar: n, renk, hiz [x, y], guc · duman: n, guc, hiz, renk, yer, yari
  sars    kısa sarsıntı: t, guc · kamera: yol [[t, yakınlık, cx, cy]]"""
import json, math, os, subprocess, sys
import cv2, numpy as np
W, H, FPS = 1080, 1920, 24
def yum(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def egri(k, t):
    if t <= k[0][0]: return np.array(k[0][1:], float)
    for a, b in zip(k, k[1:]):
        if t <= b[0]: return np.array(a[1:], float) + (np.array(b[1:], float) - np.array(a[1:], float)) * yum((t - a[0]) / (b[0] - a[0]))
    return np.array(k[-1][1:], float)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
def maske(e, us=2.2):
    x, y = e.get("yer", [.5, .5]); rx, ry = e.get("yari", [2, 2]); a = math.radians(e.get("aci", 0)); dx, dy = X - x * W, Y - y * H
    u, v = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a); return np.exp(-((np.abs(u) / (rx * W)) ** us + (np.abs(v) / (ry * H)) ** us)).astype(np.float32)
def renk(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255
class Cekim:
    def oku(s, ad):
        c = s.c; im = cv2.cvtColor(cv2.imread(os.path.join(s.kok, ad)), cv2.COLOR_BGR2RGB); k = c.get("kirp")
        if k: h, w = im.shape[:2]; im = im[int(k[1] * h):int(k[3] * h), int(k[0] * w):int(k[2] * w)]
        h, w = im.shape[:2]; o = max(W / w, H / h); im = cv2.resize(im, None, fx=o, fy=o, interpolation=cv2.INTER_LANCZOS4); h, w = im.shape[:2]; im = im[(h - H) // 2:(h - H) // 2 + H, (w - W) // 2:(w - W) // 2 + W]
        return cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -.35, 0)
    def __init__(s, c, kok):
        s.c, s.kok = c, kok; s.im = s.oku(c["kare"]); s.e = [dict(e) for e in c.get("etki", [])]; r = np.random.default_rng(c.get("tohum", 3))
        for e in s.e:
            t = e["tur"]
            if t == "kes": e["kat"], e["arka"] = s.kesik(e)
            if t in ("it", "kes"): e["yol"] = [(list(q) + [0, 1])[:5] if len(q) == 4 else list(q) + [0, 1][len(q) - 3:] if len(q) < 5 else q for q in e["yol"]]
            if t in ("it", "kumas", "isik", "golge"): e["m"] = maske(e, e.get("us", 2.2))
            if t == "alev":
                f = s.im.astype(np.float32) / 255; sicak = np.clip((f[..., 0] - f[..., 2]) * 1.6, 0, 1) * np.clip(f.max(2) * 1.5 - .35, 0, 1); e["m"] = cv2.GaussianBlur(sicak, (0, 0), 14) * (maske(e) if "yer" in e else 1)
            if t == "toz": n = e.get("n", 40); e["p"] = np.stack([r.random(n) * W, r.random(n) * H, .5 + 1.0 * r.random(n), r.random(n) * 6.28], 1)
            if t == "duman":
                g = np.zeros((H // 4, W // 4), np.float32)
                for q in (5, 9, 17): g += cv2.resize(r.random((q * 2, q)).astype(np.float32), (W // 4, H // 4), interpolation=cv2.INTER_CUBIC) / q * 5
                e["g"] = np.clip((g - g.mean()) / g.std() * .35 + .3, 0, 1); e["m"] = maske(e) if "yer" in e else np.ones((H, W), np.float32)
    def kesik(s, e):
        """Çokgenin içinde GrabCut ile nesneyi bulur; (RGBA katman, doldurulmuş arka plan)."""
        f = 4; k = cv2.resize(s.im, (W // f, H // f), interpolation=cv2.INTER_AREA); p = (np.array(e["cokgen"]) * (W // f, H // f)).astype(np.int32); m = np.full(k.shape[:2], cv2.GC_BGD, np.uint8); ic = np.zeros_like(m); cv2.fillPoly(ic, [p], 1)
        m[ic > 0] = cv2.GC_PR_FGD; cek = cv2.erode(ic, np.ones((3, 3), np.uint8), iterations=e.get("cekirdek", 14)); m[cek > 0] = cv2.GC_FGD; m[(ic > 0) & (cv2.erode(ic, np.ones((3, 3), np.uint8), iterations=2) == 0)] = cv2.GC_PR_BGD
        if e.get("tam"): a = ic.astype(np.uint8)
        else: cv2.setRNGSeed(1); cv2.grabCut(cv2.cvtColor(k, cv2.COLOR_RGB2BGR), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); a = ((m == 1) | (m == 3)).astype(np.uint8); a = cv2.morphologyEx(cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(a); a = (l == 1 + st[1:, 4].argmax()).astype(np.uint8) if n > 1 else a
        gen = 9 if e.get("arka_kare") else 2; ark = cv2.resize(s.oku(e["arka_kare"]), (W, H)) if e.get("arka_kare") else cv2.inpaint(k, cv2.dilate(a, np.ones((5, 5), np.uint8), iterations=2), 5, cv2.INPAINT_TELEA); g = cv2.dilate(a, np.ones((5, 5), np.uint8), iterations=gen).astype(np.float32); g = cv2.GaussianBlur(cv2.resize(g, (W, H)), (0, 0), 3 if gen == 2 else 14)[..., None]
        al = np.clip((cv2.GaussianBlur(cv2.resize(a.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 3.5) - .3) / .4, 0, 1); return np.dstack([s.im.astype(np.float32), al * 255]), (s.im * (1 - g) + cv2.resize(ark, (W, H), interpolation=cv2.INTER_CUBIC) * g).astype(np.uint8)
    def kare(s, t):
        t2 = t if s.c.get("akici") else math.floor(t * 12) / 12; mx, my = X.copy(), Y.copy(); hareket = False       # çizgi film duygusu: öğe 12, ışık 24 kare/sn
        for e in s.e:
            if e["tur"] == "it":
                dx, dy, a, o = egri(e["yol"], t2); cx, cy = (e.get("mil") or e["yer"])[0] * W, (e.get("mil") or e["yer"])[1] * H; a = -math.radians(a); ux, uy = X - cx - dx * W, Y - cy - dy * H
                hx, hy = (ux * math.cos(a) - uy * math.sin(a)) / o + cx, (ux * math.sin(a) + uy * math.cos(a)) / o + cy; mx += (hx - X) * e["m"]; my += (hy - Y) * e["m"]; hareket = True
            if e["tur"] == "kumas":
                a = math.radians(e.get("yon", 0)); f = (X * math.cos(a) + Y * math.sin(a)) / W * 9; g = e["guc"] * W * e["m"]; q = t2 * e.get("hiz", 3.2); mx += g * np.sin(f - q); my += .5 * g * np.sin(f * .7 - q * 1.2 + 1); hareket = True
        tab = next((e["arka"] for e in s.e if e["tur"] == "kes"), s.im); im = (cv2.remap(tab, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT) if hareket else tab).astype(np.float32) / 255
        for e in s.e:
            if e["tur"] != "kes": continue
            dx, dy, a, o = egri(e["yol"], t2); c = (np.array(e["mil"]) * (W, H)).tolist(); M = cv2.getRotationMatrix2D(c, -a, o); M[:, 2] += (dx * W, dy * H); kt = e["kat"]
            if e.get("dalga"): q = e["dalga"]; b = maske(q) if "m2" not in e else e["m2"]; e["m2"] = b; kt = cv2.remap(kt, X + q["guc"] * W * b * np.sin(Y / H * 14 - t2 * q.get("hiz", 5)), Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            L = cv2.warpAffine(kt, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if e.get("tasma") else cv2.BORDER_CONSTANT); al = L[..., 3:] / 255; im = im * (1 - al) + L[..., :3] / 255 * al
        for e in s.e:
            k = e["tur"]
            if k == "alev": g = e["guc"] * (.6 * math.sin(t * 9.1) + .4 * math.sin(t * 17.3 + 1) + .3 * math.sin(t * 5.3 + 2)); im *= 1 + (g * e["m"])[..., None]
            if k == "isik": im += (e["m"] * float(egri(e["yol"], t)[0]))[..., None] * renk(e.get("renk", "#ffc878")) * (.35 + im)
            if k == "golge": im *= 1 - (e["m"] * float(egri(e["yol"], t)[0]))[..., None]
            if k == "pirilti":
                u = (t - e["bas"]) / e["sure"]
                if 0 < u < 1:
                    a, b = np.array(e["a"]) * (W, H), np.array(e["b"]) * (W, H); p = a + (b - a) * u; d = (b - a) / np.linalg.norm(b - a); q = (X - p[0]) * d[0] + (Y - p[1]) * d[1]; n = -(X - p[0]) * d[1] + (Y - p[1]) * d[0]; g = np.exp(-(q / (e.get("boy", .07) * W)) ** 2 - (n / (e.get("en", .02) * W)) ** 2) + .5 * np.exp(-(q / 5) ** 2 - (n / (.16 * W)) ** 2) + .35 * np.exp(-(n / 4) ** 2 - (q / (.2 * W)) ** 2); im += (g * e.get("guc", 1) * math.sin(math.pi * u) ** .6)[..., None] * renk(e.get("renk", "#ffe9c4"))
            if k == "duman": g = np.roll(e["g"], (int(t * e.get("hiz", [6, -4])[1]), int(t * e.get("hiz", [6, -4])[0])), (0, 1)); im += (cv2.resize(g, (W, H)) * e["m"] * e.get("guc", .1))[..., None] * renk(e.get("renk", "#c8a878"))
            if k == "toz":
                k_ = np.zeros((H // 2, W // 2), np.float32); hx, hy = e.get("hiz", [14, -10])
                for x, y, b, f in e["p"]: cv2.circle(k_, (int(((x + t * hx * b + 14 * math.sin(t * .8 + f)) % W) / 2), int(((y + t * hy * b) % H) / 2)), 1 if b < 1.1 else 2, .5 + .5 * math.sin(t * 1.7 + f), -1, cv2.LINE_AA)
                im += cv2.resize(cv2.GaussianBlur(k_, (0, 0), 1.1), (W, H))[..., None] * renk(e.get("renk", "#ffd9a0")) * e.get("guc", .5)
        im = np.clip(im, 0, 1.6); z, cx, cy = (egri(s.c["kamera"], t) if s.c.get("kamera") else np.array([1.02, .5, .5])); sx = sy = 0; z = max(z, 1.0); cx, cy = np.clip(cx, .5 / z, 1 - .5 / z), np.clip(cy, .5 / z, 1 - .5 / z)   # çerçeve resmin dışına taşmaz: kenar yansıması fazladan gölge/kişi üretiyordu
        for e in s.e:
            if e["tur"] == "sars" and t >= e["t"]: g = e["guc"] * W * math.exp(-(t - e["t"]) * 9); sx, sy = g * math.sin(t * 70), g * math.cos(t * 83)
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(im - .62, 0, 1), (W // 4, H // 4)), (0, 0), 12), (W, H)); im = im + .32 * b
        if z != 1 or sx: im = cv2.warpAffine(im, np.float32([[z, 0, W / 2 - z * cx * W + sx], [0, z, H / 2 - z * cy * H + sy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return (np.clip(im, 0, 1) * 255).astype(np.uint8)
class Vurus:
    """Savaş dili (kare üstüne, hem çizime hem klibe): "vurus": [...]
      darbe  {t, yon:[x,y], dur}   1 kare parlama + 1 kare mürekkep (ters, iki renk) + donma, kamera darbe yönüne itilir
      cizgi  {bas, son, mer:[x,y], guc}   merkeze akan hız çizgileri, saniyede 12 çizim
      savrul {t, sure, yon}        kamera savrulması: hareket bulanıklığıyla girer
      kivil  {t, yer:[x,y], n}     kıvılcım
      renkten {t, sure, renk, ters} renkten açılır; ters=true ise renge kapanır"""
    def __init__(s, c):
        s.v = c.get("vurus", []); r = np.random.default_rng(7)
        for e in s.v:
            if e["tur"] in ("cizgi", "darbe"):
                mx, my = e.get("mer", [.5, .5]); dx, dy = X - mx * W, Y - my * H; e["a"] = ((np.arctan2(dy, dx) / (2 * math.pi) + .5) * 719).astype(np.int32); e["r"] = np.hypot(dx / W, dy / H); e["g"] = [np.where(r.random(720) > .80, .30 + .38 * r.random(720), 9).astype(np.float32) for _ in range(5)]
            if e["tur"] == "kivil": n = e.get("n", 46); a = r.random(n) * 6.28; h = .25 + 1.1 * r.random(n); e["p"] = np.stack([np.cos(a) * h, np.sin(a) * h - .35, .22 + .4 * r.random(n)], 1)
    def zaman(s, t):
        for e in s.v:
            if e["tur"] == "darbe" and t >= e["t"]: t = max(e["t"], t - e.get("dur", .16))
        return t
    def uygula(s, im, t):
        for e in s.v:
            k = e["tur"]
            if k == "savrul" and 0 <= t - e.get("t", 0) < e.get("sure", .22):
                u = 1 - (t - e.get("t", 0)) / e.get("sure", .22); u = u * u; x, y = e.get("yon", [1, 0]); n = max(3, int(u * 190)) | 1; K = np.zeros((n, n), np.float32); (cv2.line(K, (int(n / 2 - x * n / 2), int(n / 2 - y * n / 2)), (int(n / 2 + x * n / 2), int(n / 2 + y * n / 2)), 1)); K /= K.sum()
                im = cv2.resize(cv2.filter2D(cv2.resize(im, (W // 2, H // 2)), -1, cv2.resize(K, (n // 2 | 1, n // 2 | 1)) / max(1e-6, cv2.resize(K, (n // 2 | 1, n // 2 | 1)).sum())), (W, H)); im = cv2.warpAffine(im, np.float32([[1, 0, x * u * W * .55], [0, 1, y * u * H * .55]]), (W, H), borderMode=cv2.BORDER_REFLECT)
            if k == "cizgi" and e.get("bas", 0) <= t < e.get("son", 99):
                g = e["g"][int(t * 12) % 5][e["a"]]; m = np.clip((e["r"] - g) * 9, 0, 1) * e.get("guc", .8); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]; im = (im * (1 - m) + np.array(e.get("renk", [250, 238, 214]), np.float32) * m).astype(np.uint8)
            if k == "darbe" and t >= e["t"]:
                n = int(round((t - e["t"]) * FPS)); x, y = e.get("yon", [1, .3]); q = .055 * W * math.exp(-n / 3.2); im = cv2.warpAffine(im, np.float32([[1.06, 0, -W * .03 + q * x * math.cos(n * 2.1)], [0, 1.06, -H * .03 + q * y * math.cos(n * 2.4)]]), (W, H), borderMode=cv2.BORDER_REFLECT) if n < 14 else im
                if n < 2:
                    y_ = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_RGB2GRAY), (0, 0), 2); es = np.percentile(y_, 62); m = (y_ > es) ^ (n == 1); m = m ^ (e["r"] > e["g"][n][e["a"]]) if n == 0 else m
                    im = np.where(m[..., None], np.array([255, 246, 226], np.uint8), np.array([14, 12, 20] if n == 0 else [24, 40, 84], np.uint8)).astype(np.uint8)
            if k == "renkten" and (0 <= t - e.get("t", 0) < e["sure"] or e.get("ters") and t >= e["t"]):
                u = yum((t - e.get("t", 0)) / e["sure"]); u = u if e.get("ters") else 1 - u; im = cv2.addWeighted(im, 1 - u, np.full_like(im, e.get("renk", [255, 246, 226])), u, 0)
            if k == "kivil" and 0 <= t - e["t"] < .7:
                q = t - e["t"]; L = np.zeros((H, W), np.uint8); cx, cy = e["yer"][0] * W, e["yer"][1] * H
                for vx, vy, o in e["p"]:
                    if q < o: f = lambda z: (int(cx + vx * W * z * .8), int(cy + (vy * z + .9 * z * z) * W * .8)); cv2.line(L, f(max(0, q - .045)), f(q), int(255 * (1 - q / o)), 5, cv2.LINE_AA)
                L = np.maximum(L, cv2.GaussianBlur(L, (0, 0), 9)); im = np.clip(im + L[..., None] / 255. * np.array([255, 205, 120.]), 0, 255).astype(np.uint8)
        return im
def ciz(film, kok, cikti, tek=None):
    """tek=(çekim no, saniye) ise tek kare; değilse sessiz video."""
    F = json.load(open(film, encoding="utf-8")) if isinstance(film, str) else film
    if tek: q, vu = Cekim(F["cekimler"][tek[0]], kok), Vurus(F["cekimler"][tek[0]]); return vu.uygula(q.kare(vu.zaman(tek[1])), tek[1])
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", cikti], stdin=subprocess.PIPE)
    for c in F["cekimler"]:
        vu = Vurus(c)
        if c.get("video"):                                           # hazır klip (video modeli ya da poz levhası): kesimden kısaysa yavaşlatılır
            v = cv2.VideoCapture(os.path.join(kok, c["video"])); K = []
            while True:
                ok_, a = v.read()
                if not ok_: break
                K.append(a)
            b0 = round(c.get("vbas", 0) * FPS); K = K[b0:round(c["vson"] * FPS) if c.get("vson") else None]; n = round(c["sure"] * FPS); hz = min(1.0, len(K) / n); k = c.get("kirp", [0, 0, 1, 1])
            assert hz > .5, f"{c['ad']}: klip kısa ({len(K)} kare, {n} gerekli)"
            for i in range(n):
                a = K[min(len(K) - 1, int(vu.zaman(i / FPS) * FPS * hz))]; h, w = a.shape[:2]; a = a[int(k[1] * h):int(k[3] * h), int(k[0] * w):int(k[2] * w)]; h, w = a.shape[:2]; o = max(W / w, H / h); a = cv2.resize(a, None, fx=o + 1e-4, fy=o + 1e-4, interpolation=cv2.INTER_LANCZOS4); h, w = a.shape[:2]; a = a[(h - H) // 2:(h - H) // 2 + H, (w - W) // 2:(w - W) // 2 + W]
                if c.get("isit"):      # gece mavisi çekimi filmin kum tonuna çeker: parlaklık korunur, renk sepya merdiveninden alınır
                    q = c["isit"]; y_ = cv2.LUT(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (255 * (np.arange(256) / 255.) ** .72).astype(np.uint8)); s_ = np.dstack([cv2.LUT(y_, np.interp(np.arange(256), [0, 90, 170, 255], k_).astype(np.uint8)) for k_ in ([18, 52, 118, 214], [20, 78, 166, 240], [26, 108, 205, 250])]); a = cv2.addWeighted(a, 1 - q, s_, q, 0)
                p.stdin.write(vu.uygula(cv2.cvtColor(cv2.addWeighted(a, 1.3, cv2.GaussianBlur(a, (0, 0), 2), -.3, 0), cv2.COLOR_BGR2RGB), i / FPS).tobytes())
            print(c["ad"], n, "klip hızı", round(hz, 2), flush=True); continue
        q = Cekim(c, kok); n = round(c["sure"] * FPS); o = c.get("esas", c["sure"]) / c["sure"]
        for i in range(n): p.stdin.write(vu.uygula(q.kare(vu.zaman(i / FPS) * o), i / FPS).tobytes())
        print(c.get("ad", c["kare"]), n, flush=True)
    p.stdin.close(); assert p.wait() == 0
if __name__ == "__main__":
    import tarz   # tarz kalıbına uymayan bölüm çizilmez (konular/TARZ.md)
    _f = json.load(open(sys.argv[1], encoding="utf-8")); _h = [] if _f["ad"].startswith("Kapı ·") else tarz.denetle(_f)   # Kapı'nın 14 bölümü kalıptan önce onaylandı (27.12.2026)
    if _h: sys.exit("TARZA UYMUYOR:\n- " + "\n- ".join(_h))
    ciz(sys.argv[1], sys.argv[2], sys.argv[3])
