"""Çizilmiş kareyi kodla canlandırır: sabit kamera, karede tek canlı öğe. Video modeli kullanılmaz.
Çekim = {kare, sure, etki: [...]}; ölçüler görüntü genişliği/yüksekliğine oranlı (0-1), zaman saniye.
Etkiler:
  it      yumuşak kukla bükmesi: yer, yari [rx, ry], yol [[t, dx, dy, derece, ölçek]]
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
    def __init__(s, c, kok):
        s.c = c; im = cv2.cvtColor(cv2.imread(os.path.join(kok, c["kare"])), cv2.COLOR_BGR2RGB); k = c.get("kirp")
        if k: h, w = im.shape[:2]; im = im[int(k[1] * h):int(k[3] * h), int(k[0] * w):int(k[2] * w)]
        h, w = im.shape[:2]; o = max(W / w, H / h); im = cv2.resize(im, None, fx=o, fy=o, interpolation=cv2.INTER_LANCZOS4); h, w = im.shape[:2]; im = im[(h - H) // 2:(h - H) // 2 + H, (w - W) // 2:(w - W) // 2 + W]
        b = cv2.GaussianBlur(im, (0, 0), 1.6); s.im = cv2.addWeighted(im, 1.35, b, -.35, 0); s.e = [dict(e) for e in c.get("etki", [])]; r = np.random.default_rng(c.get("tohum", 3))
        for e in s.e:
            t = e["tur"]
            if t in ("it", "kumas", "isik", "golge"): e["m"] = maske(e, e.get("us", 2.2))
            if t == "alev":
                f = s.im.astype(np.float32) / 255; sicak = np.clip((f[..., 0] - f[..., 2]) * 1.6, 0, 1) * np.clip(f.max(2) * 1.5 - .35, 0, 1); e["m"] = cv2.GaussianBlur(sicak, (0, 0), 14) * (maske(e) if "yer" in e else 1)
            if t == "toz": n = e.get("n", 40); e["p"] = np.stack([r.random(n) * W, r.random(n) * H, .5 + 1.0 * r.random(n), r.random(n) * 6.28], 1)
            if t == "duman":
                g = np.zeros((H // 4, W // 4), np.float32)
                for q in (5, 9, 17): g += cv2.resize(r.random((q * 2, q)).astype(np.float32), (W // 4, H // 4), interpolation=cv2.INTER_CUBIC) / q * 5
                e["g"] = np.clip((g - g.mean()) / g.std() * .35 + .3, 0, 1); e["m"] = maske(e) if "yer" in e else np.ones((H, W), np.float32)
    def kare(s, t):
        t2 = math.floor(t * 12) / 12; mx, my = X.copy(), Y.copy(); hareket = False       # çizgi film duygusu: öğe 12, ışık 24 kare/sn
        for e in s.e:
            if e["tur"] == "it":
                dx, dy, a, o = (list(egri(e["yol"], t2)) + [0, 1])[:4] if len(e["yol"][0]) < 5 else egri(e["yol"], t2); cx, cy = (e.get("mil") or e["yer"])[0] * W, (e.get("mil") or e["yer"])[1] * H; a = -math.radians(a); ux, uy = X - cx - dx * W, Y - cy - dy * H
                hx, hy = (ux * math.cos(a) - uy * math.sin(a)) / o + cx, (ux * math.sin(a) + uy * math.cos(a)) / o + cy; mx += (hx - X) * e["m"]; my += (hy - Y) * e["m"]; hareket = True
            if e["tur"] == "kumas":
                a = math.radians(e.get("yon", 0)); f = (X * math.cos(a) + Y * math.sin(a)) / W * 9; g = e["guc"] * W * e["m"]; q = t2 * e.get("hiz", 3.2); mx += g * np.sin(f - q); my += .5 * g * np.sin(f * .7 - q * 1.2 + 1); hareket = True
        im = (cv2.remap(s.im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT) if hareket else s.im).astype(np.float32) / 255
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
        im = np.clip(im, 0, 1.6); z, cx, cy = (egri(s.c["kamera"], t) if s.c.get("kamera") else np.array([1.02, .5, .5])); sx = sy = 0
        for e in s.e:
            if e["tur"] == "sars" and t >= e["t"]: g = e["guc"] * W * math.exp(-(t - e["t"]) * 9); sx, sy = g * math.sin(t * 70), g * math.cos(t * 83)
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(np.clip(im - .62, 0, 1), (W // 4, H // 4)), (0, 0), 12), (W, H)); im = im + .55 * b
        if z != 1 or sx: im = cv2.warpAffine(im, np.float32([[z, 0, W / 2 - z * cx * W + sx], [0, z, H / 2 - z * cy * H + sy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return (np.clip(im, 0, 1) * 255).astype(np.uint8)
def ciz(film, kok, cikti, tek=None):
    """tek=(çekim no, saniye) ise tek kare; değilse sessiz video."""
    F = json.load(open(film, encoding="utf-8")) if isinstance(film, str) else film
    if tek: return Cekim(F["cekimler"][tek[0]], kok).kare(tek[1])
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p", cikti], stdin=subprocess.PIPE)
    for c in F["cekimler"]:
        q = Cekim(c, kok); n = round(c["sure"] * FPS); o = c.get("esas", c["sure"]) / c["sure"]
        for i in range(n): p.stdin.write(q.kare(i / FPS * o).tobytes())
        print(c.get("ad", c["kare"]), n, flush=True)
    p.stdin.close(); assert p.wait() == 0
if __name__ == "__main__": ciz(sys.argv[1], sys.argv[2], sys.argv[3])
