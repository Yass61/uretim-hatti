"""Poz levhasından çizgi film hareketi (video modeli yok). Levha: 2x2 ardışık duruş, yeşil zemin (kare_uret.py `levha`).
Duruş saniyede 8 kez değişir (animede 'üçerli'), kamera ve ışık 24 kare akar."""
import cv2, numpy as np
W, H, FPS = 1080, 1920, 24
def yesil_sil(a):
    """BGR → BGRA; yeşil zemin saydam, kenara sızan yeşil temizlenir."""
    b, g, r = [x.astype(np.int32) for x in cv2.split(a)]; m = np.maximum(b, r); f = g - m
    al = np.clip(255 - (f - 14) * 255 // 40, 0, 255).astype(np.uint8); al = cv2.erode(al, np.ones((3, 3), np.uint8)); al = cv2.GaussianBlur(al, (3, 3), 0)
    n, l, s, _ = cv2.connectedComponentsWithStats((al > 60).astype(np.uint8))   # küçük lekeleri at
    if n > 1: al[~np.isin(l, [i for i in range(1, n) if s[i, 4] > s[1:, 4].max() * .1])] = 0
    return cv2.merge([a[..., 0], np.minimum(g, m).astype(np.uint8), a[..., 2], al])
def panel(yol, sut=2, sat=2, pay=44):
    a = cv2.imread(yol); h, w = a.shape[0] // sat, a.shape[1] // sut
    return [yesil_sil(a[j * h + pay:(j + 1) * h - pay, i * w + pay:(i + 1) * w - pay]) for j in range(sat) for i in range(sut)]
def bas(k, c, M, isik=(1, 1, 1), alfa=1.0, yari=0):
    """c hücresini M dönüşümüyle k karesine basar."""
    p = c.copy(); al = c[..., 3]
    for i in range(3): p[..., i] = cv2.multiply(cv2.convertScaleAbs(c[..., i], alpha=isik[i]), al, scale=1 / 255)
    y = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_AREA if abs(M[0, 0]) + abs(M[0, 1]) < .9 else cv2.INTER_LINEAR)
    if yari: y = cv2.GaussianBlur(y, (0, 0), yari)
    if alfa < 1: y = cv2.convertScaleAbs(y, alpha=alfa)
    t = cv2.merge([255 - y[..., 3]] * 3); return cv2.add(cv2.multiply(k, t, scale=1 / 255), y[..., :3])
def yerlestir(cx, cy, x, y, o=1.0, aci=0.0, ayna=False):
    """hücredeki (cx,cy) noktası karedeki (x,y)'ye gelir; ölçek o, açı derece."""
    r = np.deg2rad(aci); a, b = o * np.cos(r), o * np.sin(r); s = -1 if ayna else 1
    return np.float32([[a * s, -b, x - a * s * cx + b * cy], [b * s, a, y - b * s * cx - a * cy]])
def yumusak(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
