"""Âyetin Hikâyesi film şablonu (Blender, bpy 5.3.1). Film bir JSON dosyasıdır: kişiler, mekânlar, çekimler.

  python blender/sablon.py <film.json> kare <sn> [yüzde] [örnek]   tek kare → cikti/kare_<sn>.png
  python blender/sablon.py <film.json> aralik <ilk> <son>           kare aralığı → cikti/f/00000.png
Kurallar: yüz çizilmez (düz ten yüzeyi). Peygamberimiz (s.a.v.) hiçbir biçimde sahneye konmaz.
Kişiler 12 kare/sn (kukla hissi), kamera ve ışık 24 kare/sn akar. Her kare zamanın fonksiyonudur; ayrı ayrı çizilebilir.
Yöntem kaynakları (kod alınmadı): remi-kailli/blender-procedural-animation-skill, glitch00010/blender-procedural-scenes,
DisturbedMediaGroup/claude-animation-skill (MIT); lemomo-ai/lemo-opuscar yönetmenlik ilkeleri.
"""
import bpy, json, math, os, random, sys
from mathutils import Matrix, Vector
FPS, V = 24, Vector
CIKTI = os.environ.get("CIKTI", "cikti")
PALET = {"lacivert": "#0b1a45", "safak": "#3f4f8e", "zumrut": "#1c6b62", "narcicegi": "#a23a26", "altin": "#d6a94a", "kum": "#a5754a",
         "kerpic": "#b07d4e", "ahsap": "#5a3a22", "ten": "#c08a62", "sakal": "#4a3426", "keten": "#e9dcc0", "kil": "#a45c35", "gece": "#46507f"}

def srgb(h):
    h = PALET.get(h, h).lstrip("#")
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1,)
def yumusak(t): t = min(1, max(0, t)); return t * t * t * (t * (6 * t - 15) + 10)
def ara(a, b, t): return a + (b - a) * t
def egri(anahtar, t):
    """[[sn, değer], ...] → t anındaki değer; anahtarlar arasında yumuşak geçiş (değer sayı ya da liste)."""
    if t <= anahtar[0][0]: return anahtar[0][1]
    for (t0, a), (t1, b) in zip(anahtar, anahtar[1:]):
        if t <= t1:
            u = yumusak((t - t0) / (t1 - t0))
            return [ara(x, y, u) for x, y in zip(a, b)] if isinstance(a, (list, tuple)) else ara(a, b, u)
    return anahtar[-1][1]

# ---------- malzeme ----------
def mat(renk, tur="kumas", parlak=0, ad=None):
    ad = ad or f"{renk}-{tur}-{parlak}"
    if ad in bpy.data.materials: return bpy.data.materials[ad]
    m = bpy.data.materials.new(ad); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]; c = srgb(renk); b.inputs["Base Color"].default_value = c; b.inputs["Roughness"].default_value = .9
    if parlak: b.inputs["Emission Color"].default_value = c; b.inputs["Emission Strength"].default_value = parlak; return m
    co = n.new("ShaderNodeTexCoord").outputs["Object"]
    olcek, fark, dok, doku = {"kumas": (3.2, .16, 95, .10), "duvar": (1.7, .24, 26, .35), "zemin": (1.1, .22, 38, .3), "ahsap": (7, .3, 30, .3),
                        "ten": (3, .03, 40, .02), "kil": (6, .14, 40, .15), "sakal": (18, .25, 70, .5), "hasir": (5, .12, 40, .5)}[tur]
    no = n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = olcek; no.inputs["Detail"].default_value = 5; l.new(co, no.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[1].position = .3, .72
    e[0].color = tuple(x * (1 - fark * 1.6) for x in c[:3]) + (1,); e[1].color = tuple(min(1, x * (1 + fark)) for x in c[:3]) + (1,)
    l.new(no.outputs["Fac"], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"])
    if tur in ("kumas", "hasir"):                                   # dokuma: çapraz iki dalga
        y = []
        for eks in ("X", "Z") if tur == "kumas" else ("X", "Y"):
            w = n.new("ShaderNodeTexWave"); w.bands_direction = eks; w.inputs["Scale"].default_value = dok; w.inputs["Distortion"].default_value = .6; l.new(co, w.inputs["Vector"]); y.append(w)
        k = n.new("ShaderNodeMath"); k.operation = "ADD"; l.new(y[0].outputs["Fac"], k.inputs[0]); l.new(y[1].outputs["Fac"], k.inputs[1]); h = k.outputs[0]
    else:
        w = n.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = dok; w.inputs["Detail"].default_value = 7; l.new(co, w.inputs["Vector"]); h = w.outputs["Fac"]
    bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = doku; bu.inputs["Distance"].default_value = .02; l.new(h, bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"])
    if tur == "kumas": b.inputs["Sheen Weight"].default_value = .35; b.inputs["Sheen Roughness"].default_value = .5
    if tur == "ten": b.inputs["Roughness"].default_value = .62; b.inputs["Subsurface Weight"].default_value = .08
    return m

# ---------- geometri ----------
def orgu(ad, v, f, m, ust=None, duz=True, kalin=0):
    me = bpy.data.meshes.new(ad); me.from_pydata([tuple(p) for p in v], [], f); me.update(); o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(m); me.polygons.foreach_set("use_smooth", [duz] * len(me.polygons))
    if kalin: s = o.modifiers.new("k", "SOLIDIFY"); s.thickness = kalin; s.offset = 0
    if ust: o.parent = ust
    return o
def spline(noktalar, n):
    """Catmull-Rom: az noktadan pürüzsüz profil."""
    p = [V(q) for q in noktalar]; p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]; o = []
    for i in range(1, len(p) - 2):
        for j in range(n):
            t = j / n; a, b, c, d = p[i - 1:i + 3]; o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [p[-2]]
def izgara(M, N, kapali=True):
    return [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(M - 1) for i in range(N if kapali else N - 1)]
def boru(ad, yol, yaricap, m, ust=None, N=18, kalin=0, uc=True, bas_uc=True):
    """Yol boyunca kesit süpürür; uçlar yarım küreyle kapanır."""
    yol = [V(p) for p in yol]; v = []; q = None; P = []
    def halka(c, y, r): P.append([c + (y @ V((math.cos(2 * math.pi * i / N) * r, math.sin(2 * math.pi * i / N) * r, 0))) for i in range(N)])
    for i, p in enumerate(yol):
        d = (yol[min(i + 1, len(yol) - 1)] - yol[max(i - 1, 0)]).normalized()
        q = d.to_track_quat("Z", "Y") if q is None else (q @ V((0, 0, 1))).rotation_difference(d) @ q
        r = yaricap(i / (len(yol) - 1)) if callable(yaricap) else yaricap
        if i == 0 and bas_uc:
            for a in (80, 50, 22): halka(p - d * r * math.sin(math.radians(a)), q, r * math.cos(math.radians(a)))
        halka(p, q, r)
        if i == len(yol) - 1 and uc:
            for a in (22, 50, 80): halka(p + d * r * math.sin(math.radians(a)), q, r * math.cos(math.radians(a)))
    for h in P: v += h
    return orgu(ad, v, izgara(len(P), N), m, ust, True, kalin)
def kure(ad, p, r, m, ust=None, s=(1, 1, 1)):
    R, N = 24, 36; v = [V(p) + V((r * s[0] * math.sin(math.pi * j / (R - 1)) * math.cos(2 * math.pi * i / N), r * s[1] * math.sin(math.pi * j / (R - 1)) * math.sin(2 * math.pi * i / N), r * s[2] * math.cos(math.pi * j / (R - 1)))) for j in range(R) for i in range(N)]
    return orgu(ad, v, [f[::-1] for f in izgara(R, N)], m, ust)
def torna(ad, prof, m, yer=(0, 0, 0), N=48):
    s = spline([(r, 0, z) for r, z in prof], 6); v = [V(yer) + V((max(.001, p.x) * math.cos(2 * math.pi * i / N), max(.001, p.x) * math.sin(2 * math.pi * i / N), p.z)) for p in s for i in range(N)]
    return orgu(ad, v, izgara(len(s), N), m, kalin=.012)
def kutu(ad, c, s, m, pah=.03, don=0, oyuk=()):
    x, y, z = (a / 2 for a in s); v = [(i * x, j * y, k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = orgu(ad, v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, duz=False); o.location = c; o.rotation_euler[2] = don
    for i, (oc, os_, kemer) in enumerate(oyuk):                     # kapı / niş: kemerli kesici
        K = [(-os_[0] / 2, 0), (os_[0] / 2, 0)]; h = os_[2] - (os_[0] / 2 if kemer else 0); K += [(os_[0] / 2 * math.cos(a * math.pi / 14), h + os_[0] / 2 * math.sin(a * math.pi / 14)) for a in range(15)] if kemer else [(os_[0] / 2, h), (-os_[0] / 2, h)]
        n = len(K); w = [(a, -os_[1] / 2, b) for a, b in K] + [(a, os_[1] / 2, b) for a, b in K]
        k = orgu("kesici", w, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i_ + 1) % n, i_, i_ + n, (i_ + 1) % n + n) for i_ in range(n)], m, duz=False); k.location = oc; k.hide_render = True; k.hide_viewport = True
        b = o.modifiers.new("o", "BOOLEAN"); b.object = k; b.solver = "EXACT"
    if pah: b = o.modifiers.new("p", "BEVEL"); b.width = pah; b.segments = 3; b.limit_method = "ANGLE"; b.harden_normals = False
    return o

# ---------- kişi ----------
def el(ad, bilek, yon, avuc, m, ust, kapali=.25):
    """Avuç + dört parmak + başparmak. yon: parmak yönü, avuc: avuç içinin baktığı yön."""
    f = V(yon).normalized(); a = (V(avuc) - V(avuc).dot(f) * f).normalized(); s = f.cross(a); b = V(bilek)
    boru(ad + "_a", [b - f * .02, b + f * .025, b + f * .062], lambda t: ara(.026, .036, t), m, ust, 14)
    for i, (k, L) in enumerate(((-.027, .058), (-.009, .068), (.009, .065), (.027, .05))):
        q = [b + f * .06 + s * k]
        for j in range(3): d = (f * math.cos(kapali * (j + .6)) + a * math.sin(kapali * (j + .6))); q.append(q[-1] + d * L / 3)
        boru(f"{ad}_p{i}", q, lambda t: .0125 - .003 * t, m, ust, 10)
    isaret = -1 if ad.endswith("0") else 1
    boru(ad + "_b", [b + f * .012 + s * .028 * isaret, b + f * .04 + s * .05 * isaret + a * .01, b + f * .068 + s * .056 * isaret + a * .016], .0125, m, ust, 10)
def kol(ad, omuz, hedef, m, ten, ust, avuc, dirsek_yon, agiz=.078, kapali=.25, parmak=None, tam=True):
    S, H = V(omuz), V(hedef); L1, L2 = .31, .29; d = H - S; u = min(d.length, .985 * (L1 + L2)); d.normalize(); H = S + d * u
    a = (L1 * L1 - L2 * L2 + u * u) / (2 * u); h = math.sqrt(max(0, L1 * L1 - a * a)); p = V(dirsek_yon); p = (p - p.dot(d) * d).normalized(); E = S + d * a + p * h   # iki kemikli IK
    yol = spline([S, ara(S, E, .55), E + (S + H - 2 * E) * .06, ara(E, H, .5), H], 6)
    boru(ad + "_kol", yol, lambda t: (ara(.088, .070, t) if tam else ara(.060, .072, yumusak(t / .4))) - .008 * math.sin(math.pi * min(1, t * 1.2)) + (agiz - .066) * max(0, (t - .55) / .45) ** 1.5, m, ust, 28, .012, uc=False)
    g = (H - E).normalized(); y = V(parmak).normalized() if parmak else g; boru(ad + "_bilek", [H - g * .05, H + g * .03], .030, ten, ust, 14); el(ad, H + g * .035, y, avuc, ten, ust, kapali)
def bas_don(p, bas, egim, donus, yan, boyun=1.50):
    """Boyun üstünü yumuşak ağırlıkla döndürür: örtü ve baş birlikte bükülür."""
    w = yumusak((p.z - boyun + .06) / .16)
    if w == 0: return p
    R = Matrix.Rotation(donus * w, 3, "Z") @ Matrix.Rotation(egim * w, 3, "X") @ Matrix.Rotation(yan * w, 3, "Y"); q = V((0, .01, boyun)); return q + R @ (p - q)
def kisi(ad, t, k, durus):
    """durus: yer, yon(°), egim/donus/yan (baş °), one (gövde °), sag/sol el hedefi, avuc yönü."""
    for o in [o for o in bpy.data.objects if o.name.startswith(ad + "~")]:
        me = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if me and me.users == 0: bpy.data.meshes.remove(me)
    A = ad + "~"; kok = bpy.data.objects.new(A + "kok", None); bpy.context.scene.collection.objects.link(kok)
    D = lambda x, y=0: durus.get(x, y); r = math.radians; kadin = k["tur"] == "kadin"
    kok.location = V(D("yer", [0, 0, 0])) + V((0, 0, .016 * abs(math.sin(math.pi * 1.9 * t)) * D("yuru"))); kok.rotation_euler[2] = r(D("yon")); kok.scale = (k.get("boy", 1),) * 3
    cub, ten, ort = mat(k["cubbe"]), mat(k.get("ten", "ten"), "ten"), mat(k["ortu"]); nefes = .006 * math.sin(2 * math.pi * t / 3.4)
    eg = (r(D("egim")), r(D("donus")), r(D("yan"))); one = r(D("one"))
    def govde(p):                                                  # gövde kalçadan öne eğilir
        w = yumusak((p.z - .75) / .5); return V((0, 0, .8)) + Matrix.Rotation(one * w, 3, "X") @ (p - V((0, 0, .8))) if w else p
    B = lambda p: govde(bas_don(p, None, *eg))
    # etek ve gövde: kıvrımlı torna
    N = 160; pr = [(.43, 0), (.415, .10), (.365, .42), (.315, .74), (.268, .99), (.275, 1.14), (.29, 1.27), (.262, 1.38), (.17, 1.455), (.085, 1.50)] if kadin else [(.40, 0), (.39, .1), (.35, .42), (.315, .74), (.285, 1.0), (.305, 1.18), (.325, 1.32), (.29, 1.42), (.17, 1.49), (.085, 1.53)]
    s = spline([(a, 0, z) for a, z in pr], 6); v = []; rnd = random.Random(ad); faz = [rnd.uniform(0, 6.28) for _ in range(4)]
    for p in s:
        w = max(0, 1 - p.z / 1.02) ** 1.15
        for i in range(N):
            a = 2 * math.pi * i / N; kv = .030 * math.sin(9 * a + faz[0]) + .016 * math.sin(17 * a + faz[1]) + .010 * math.sin(26 * a + faz[2] + 3 * p.z); kv = kv * w + .006 * math.sin(13 * a + 9 * p.z) * (p.z > .95) * (p.z < 1.4)
            R = p.x + kv + (nefes if 1 < p.z < 1.42 else 0); x, y = R * math.cos(a), .80 * R * math.sin(a); sal = D("salin") * w * .06 + D("yuru") * w * .045 * math.sin(math.pi * 1.9 * t); y -= D("yuru") * w * .05 * math.cos(math.pi * 3.8 * t) * (1 if y < 0 else -.3); v.append(govde(V((x + sal, y, max(p.z, .004)))))
    orgu(A + "govde", v, izgara(len(s), N), cub, kok)
    kure(A + "yuz", (0, 0, 0), 1, ten, kok); yz = bpy.data.objects[A + "yuz"]
    for q in yz.data.vertices: c = q.co; q.co = B(V((c.x * ((.122 if kadin else .108) - .020 * max(0, -c.z)), c.y * (.142 if kadin else .122) - (.022 if kadin else .012), c.z * .15 + (1.70 if kadin else 1.725))))
    boru(A + "boyun", [B(V((0, .01, z))) for z in (1.44, 1.52, 1.60)], .056, ten, kok)
    if kadin:                                                      # tek parça örtü, yüz açıklığı elips
        z0 = 1.705; ps = spline([(.002, 0, 1.892), (.075, 0, 1.880), (.128, 0, 1.835), (.150, 0, 1.755), (.146, 0, 1.665), (.138, 0, 1.595), (.150, 0, 1.545), (.205, 0, 1.485), (.285, 0, 1.41), (.325, 0, 1.31), (.338, 0, 1.22), (.345, 0, 1.15)], 10); N = 168; M = len(ps); v = []; dis = []
        for p in ps:
            w = max(0, (1.50 - p.z) / .40)
            for i in range(N):
                a = -math.pi / 2 + 2 * math.pi * (i / N) ; aa = (i / N if i <= N / 2 else i / N - 1) * 2 * math.pi; z = p.z; e = math.hypot(aa / .74, (z - z0) / .112)
                if .62 < e < 1: aa, z = aa / e, z0 + (z - z0) / e
                dis.append(e < .999); a = -math.pi / 2 + aa
                kv = w * (.020 * math.sin(8 * aa + faz[1]) + .012 * math.sin(15 * aa + faz[3] + 4 * z)) + .004 * math.sin(11 * aa + 22 * z) * (z < 1.62)
                R = p.x + kv; et = -.006 * math.exp(-((z - z0) / .13) ** 2) * math.exp(-(aa / .95) ** 4); uc = .05 * w * w * math.cos(2 * aa) 
                v.append(B(V((R * math.cos(a), (.86 if z < 1.55 else 1.0) * R * math.sin(a) + et + .012, z - uc))))
        f = [q for q in izgara(M, N) if sum(dis[i] for i in q) < 3 and not all(math.hypot(((i % N) / N if i % N <= N / 2 else (i % N) / N - 1) * 2 * math.pi / .74, (ps[i // N].z - z0) / .112) < 1 for i in q)]
        orgu(A + "ortu", v, [q[::-1] for q in f], ort, kok, True, .010)
        kn = []
        for q in range(61):                                        # örtü kenarı: ince altın şerit
            b_ = 2 * math.pi * q / 60; a = -math.pi / 2 + .74 * math.cos(b_); z = z0 + .112 * math.sin(b_); Rk = min((abs(x.z - z), x.x) for x in ps)[1] + .002; kn.append(B(V((Rk * math.cos(a), Rk * math.sin(a) + .006, z))))
        boru(A + "kenar", kn, .0055, mat("keten"), kok, 8, uc=False, bas_uc=False)
    else:                                                          # sakal: yüz kabuğundan büyür; sarık: çapraz dolamalar
        R_, N = 40, 64; v, f = [], []; ad_ = {}; zc = 1.725
        for j in range(R_):
            for i in range(N):
                b_, a = math.pi * j / (R_ - 1), 2 * math.pi * i / N; d = V((math.sin(b_) * math.cos(a), math.sin(b_) * math.sin(a), math.cos(b_))); u = max(0, -d.z + .05); on = max(0, -d.y)
                v.append(B(V((d.x * (.116 - .02 * u), d.y * .132 - .014 - .030 * u * on, d.z * .156 + zc - .105 * u ** 1.5 * (.35 + on))))); ad_[len(v) - 1] = (d.z < -.20 + .62 * abs(d.x) ** 1.4 and d.y < .28) or (d.y > .10 and -.86 < d.z < .7)
        f = [q[::-1] for q in izgara(R_, N) if sum(ad_[i] for i in q) >= 3]; orgu(A + "sakal", v, f, mat("sakal", "sakal"), kok, True, .012)
        kure(A + "takke", (0, 0, 0), 1, ort, kok); tk = bpy.data.objects[A + "takke"]
        for q in tk.data.vertices: c = q.co; q.co = B(V((c.x * .118, c.y * .130 - .002, c.z * .100 + 1.838)))
        for i, (h, eg1, eg2, R, rr) in enumerate(((1.800, .10, .05, .118, .030), (1.822, -.13, .16, .121, .032), (1.846, .16, -.14, .116, .031), (1.868, -.06, .10, .098, .028))):
            boru(f"{A}sarik{i}", [B(V((R * math.cos(a), R * 1.08 * math.sin(a), h + eg1 * R * math.cos(a) + eg2 * R * math.sin(a)))) for a in [2 * math.pi * j / 48 for j in range(49)]], rr, ort, kok, 14, uc=False, bas_uc=False)
        boru(A + "kusak", [govde(V((.293 * math.cos(a), .236 * math.sin(a), .985 + .012 * math.sin(a)))) for a in [2 * math.pi * j / 48 for j in range(49)]], .034, mat("altin"), kok, 14, uc=False, bas_uc=False)
        for x in (-.11, .11): kure(f"{A}ayak{x}", (x, -.33, .035), .06, mat("ahsap", "ahsap"), kok, (.8, 1.7, .6))
    if D("kilic"):                                                 # belde kın
        boru(A + "kin", [govde(V((.27, .02 + .10 * i, 1.0 - .20 * i))) for i in range(5)], .026, mat("#3a2215", "sakal"), kok, 14); boru(A + "kabza", [govde(V((.27, -.02, 1.02))), govde(V((.27, -.13, 1.16)))], .018, mat("altin"), kok, 12)
    om = 1.30 if kadin else 1.355; g = .195 if kadin else .228
    for i, (yn, tz, av) in enumerate(((-1, "sag", "sag_avuc"), (1, "sol", "sol_avuc"))):
        h = V(D(tz, [.20 * yn, -.26, 1.0])); kol(f"{A}{i}", govde(V((g * yn, 0, om))), govde(h), cub, ten, kok, D(av, [-yn, 0, .3]), D("dirsek", [yn * .8, .45, -.7]) if "dirsek" in durus else [yn * .8, .45, -.7], .078, D("parmak", .25), D(tz + "_yon", None), not kadin)
    return kok

# ---------- mekân ----------
def isik(tur, p, guc, renk, boy=.3, hedef=None, aci=None, ad="isik"):
    d = bpy.data.lights.new(ad, tur); d.energy = guc; d.color = srgb(renk)[:3]
    if tur == "AREA": d.size = boy
    elif tur == "SUN": d.angle = boy
    else: d.shadow_soft_size = boy
    if aci: d.spot_size = math.radians(aci); d.spot_blend = .9
    o = bpy.data.objects.new(ad, d); bpy.context.scene.collection.objects.link(o); o.location = p
    if hedef: o.rotation_euler = (V(hedef) - V(p)).to_track_quat("-Z", "Y").to_euler()
    return o
def gokyuzu(ust, alt, guc, orta=None):
    w = bpy.data.worlds.new("g"); bpy.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links
    s, r = n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeValToRGB"); l.new(n.new("ShaderNodeTexCoord").outputs["Generated"], s.inputs[0]); l.new(s.outputs[2], r.inputs[0]); l.new(r.outputs[0], n["Background"].inputs[0]); n["Background"].inputs[1].default_value = guc
    e = r.color_ramp.elements; e[0].color, e[1].color = srgb(alt), srgb(ust); e[1].position = .6
def yildizlar(n, y, xs, z0, z1, tohum=3):
    """Altın yıldızlar: sekiz kollu küçük varak parçaları; her biri kendi hızında parıldar."""
    rnd = random.Random(tohum)
    for i in range(n):
        R = rnd.choice([.05, .06, .08, .15]) * y / 20; x, z = rnd.uniform(-xs, xs), rnd.uniform(z0, z1); v = [(x, y, z)] + [(x + R * (1 if j % 4 == 0 else .52 if j % 2 == 0 else .20) * math.cos(j * math.pi / 8 + .2), y, z + R * (1 if j % 4 == 0 else .52 if j % 2 == 0 else .20) * math.sin(j * math.pi / 8 + .2)) for j in range(16)]
        orgu(f"yildiz{i}", v, [(0, j + 1, (j + 1) % 16 + 1) for j in range(16)], mat("#ffb640", parlak=1, ad=f"yildiz{i % 7}"), duz=False)
def kandil(p, guc=60):
    k = mat("kil", "kil"); torna("kandil", [(0, 0), (.05, .004), (.085, .03), (.075, .055), (.035, .066), (.02, .062)], k, p); boru("agiz", [V(p) + V((.06, 0, .035)), V(p) + V((.11, 0, .045)), V(p) + V((.135, 0, .055))], .018, k)
    boru("alev", [V(p) + V((.138, 0, .07)), V(p) + V((.139, 0, .095)), V(p) + V((.137, 0, .13))], lambda t: .012 * (1 - t) ** .7 + .002, mat("#ffb14a", parlak=14), N=10); isik("POINT", V(p) + V((.13, -.20, .20)), guc, "#ff9f45", .05, ad="alev_isik")
def palmiye(x, y, h, tohum=1):
    rnd = random.Random(tohum); g = mat("ahsap", "ahsap"); y_ = mat("#2e5a41"); eg = rnd.uniform(-.25, .25)
    boru("govde", [(x + eg * (i / 9) ** 2, y, h * i / 9) for i in range(10)], lambda t: .13 - .05 * t + .008 * math.sin(60 * t), g, N=14); x += eg
    for i in range(17):
        a, L, k = i * 2.4, rnd.uniform(1.0, 1.35), rnd.uniform(.35, .75); v, f = [], []
        for j in range(15):
            u = j / 14; r = L * u; z = h + k * math.sin(u * 2) - .95 * u * u; w = .17 * math.sin(math.pi * min(1, u * .88 + .1)) * (1 if j % 2 else .62)
            for s in (-1, 0, 1): v.append((x + r * math.cos(a) - s * w * math.sin(a), y + r * math.sin(a) + s * w * math.cos(a), z - .07 * abs(s)))
        for j in range(14):
            for s in (0, 1): f.append((3 * j + s, 3 * j + s + 1, 3 * j + s + 4, 3 * j + s + 3))
        orgu("yaprak", v, f, y_, kalin=.006)
def ev(x, y, w, d, h, kapi=0, don=0, isikli=True):
    m = mat("kerpic", "duvar"); a = mat("ahsap", "ahsap"); on = y - d / 2
    kutu("ev", (x, y, h / 2), (w, d, h), m, .07, oyuk=[((x + kapi, on, 0), (.62, .5, 1.22), True), ((x + kapi + (.75 if kapi < 0 else -.75), on, h - .75), (.24, .4, .34), True)])
    kutu("korkuluk", (x, y, h + .05), (w + .07, d + .07, .13), m, .05)
    for i in range(int(w / .42)): boru("hatil", [(x - w / 2 + .26 + i * .42, on + .1, h - .26), (x - w / 2 + .26 + i * .42, on - .20, h - .27)], .04, a, N=12)
    kutu("esik", (x + kapi, on - .04, .03), (.8, .28, .06), a, .02)
    if isikli:
        kutu("ic", (x + kapi, on + .24, .6), (.6, .02, 1.2), mat("#ff9d1c", parlak=.42), 0); kutu("ic2", (x + kapi + (.75 if kapi < 0 else -.75), on + .19, h - .6), (.3, .02, .4), mat("#ff9d1c", parlak=.42), 0); isik("POINT", (x + kapi, on - .12, .7), 8, "#ffa64a", .15)
def tepeler():
    for x, y, a, b, c in [(-9, 34, 12, 4, 2.4), (7, 36, 14, 4, 3.1), (20, 34, 9, 4, 2.2), (-22, 37, 11, 4, 3.4)]: kure("tepe", (x, y, -.5), 1, mat("gece", "zemin"), None, (a, b, c))
def oda():
    d, z, a = mat("kerpic", "duvar"), mat("kum", "zemin"), mat("ahsap", "ahsap"); gokyuzu("lacivert", "safak", .45); yildizlar(150, 14, 7, 1.0, 9)
    kutu("zemin", (0, 0, -.05), (9, 9, .1), z, 0); kutu("arka", (0, 2.3, 1.7), (4.6, .34, 3.4), d, .035, oyuk=[((-.28, 2.3, -.02), (.86, 1, 1.98), True), ((1.12, 2.10, 1.28), (.5, .5, .62), True)])
    for x in (-2.15, 2.15): kutu("yan", (x, 0, 1.7), (.3, 6, 3.4), d, .04)
    for i in range(8): boru("kiris", [(-2.3, 1.95 - i * .62, 3.02), (2.3, 1.95 - i * .62, 3.0)], .082, a, N=16)
    kutu("tavan", (0, 0, 3.2), (4.8, 6, .12), mat("#7a5a36", "hasir"), 0); kutu("hasir", (.05, .55, .012), (2.5, 1.75, .024), mat("#c9a262", "hasir"), .008)
    for x in (-1.12, 1.22): kutu("serit", (x, .55, .026), (.07, 1.75, .006), mat("narcicegi"), 0)
    kutu("ortu", (-1.42, 2.105, 1.62), (.62, .03, .95), mat("narcicegi"), .012); 
    for h in (1.27, 1.97): kutu("ortu2", (-1.42, 2.085, h), (.62, .02, .06), mat("altin"), .005)
    torna("testi", [(0, 0), (.12, .005), (.19, .13), (.185, .28), (.09, .40), (.07, .46), (.10, .51)], mat("kil", "kil"), (1.62, 1.75, 0)); torna("canak", [(0, 0), (.07, .004), (.13, .05), (.16, .10)], mat("kil", "kil"), (1.30, 1.50, 0))
    kandil((1.04, 1.99, 1.29), 24); isik("AREA", (-1.6, -2.6, 2.7), 125, "#ffc48c", 1.8, (.1, .6, 1.1)); isik("AREA", (-.28, 3.4, 1.6), 95, "#7fa3ea", .9, (.1, .2, 1.0)); isik("AREA", (1.9, -1.6, 1.8), 16, "#8fa9e6", 1.2, (-.2, .6, 1.2))
def avlu():
    gokyuzu("lacivert", "safak", .62); yildizlar(110, 30, 12, 3.5, 24); tepeler(); kutu("zemin", (0, 8, -.05), (60, 60, .1), mat("kum", "zemin"), 0)
    ev(-2.45, 4.3, 2.3, 2.2, 2.05, .45); ev(2.65, 4.9, 2.5, 2.2, 2.4, -.5); ev(.15, 8.6, 2.9, 2.0, 1.9, .3); palmiye(1.35, 7.0, 3.3, 2); palmiye(-1.2, 7.3, 2.8, 5)
    torna("testi", [(0, 0), (.12, .005), (.19, .13), (.185, .28), (.09, .40), (.07, .46), (.10, .51)], mat("kil", "kil"), (-1.15, 2.6, 0))
    isik("SUN", (3, -2, 6), .9, "#9db6f2", .03, (-.6, 2, 0)); isik("SPOT", (1.6, 2.6, 6.5), 620, "#ffe3b0", .35, (0, .3, .9), 26); isik("AREA", (-2.2, -2.6, 1.9), 62, "#ffb27a", 2.2, (0, .4, 1.1))
def sehir():
    gokyuzu("lacivert", "safak", .7); yildizlar(150, 34, 14, 6, 30, 8); tepeler(); kutu("zemin", (0, 14, -.05), (80, 80, .1), mat("kum", "zemin"), 0)
    for x, y, w, h, k in [(-2.7, 3.2, 2.2, 1.7, .4), (2.6, 2.8, 2.1, 1.5, -.4), (-1.3, 6.3, 2.0, 2.0, .4), (2.8, 6.7, 2.4, 1.9, -.5), (.6, 9.4, 2.4, 1.8, .4), (-3.9, 8.8, 2.2, 2.2, .4), (4.8, 10.4, 2.4, 2.0, -.4), (-1.9, 12.6, 2.6, 1.8, .4), (2.2, 13.8, 2.6, 2.1, -.4)]: ev(x, y, w, 1.8, h, k)
    for i, a in enumerate([(-4.2, 5.6, 3.2), (.95, 5.1, 2.7), (4.3, 8.2, 3.4), (-.4, 10.8, 3.0)]): palmiye(*a, i + 3)
    isik("SUN", (4, -4, 8), 1.0, "#9db6f2", .03, (0, 6, 0)); isik("AREA", (-3, -3, 4), 130, "#ffb27a", 3, (0, 4, 0)); huzme((0, 7.9), 24)
def huzme(xy, boy):
    """Göğe doğru güçlenen yumuşak ışık; bir kişinin üstüne konmaz (yalnız âyet sahnesi)."""
    m = bpy.data.materials.new("huzme"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); e, t, mx, o, a = (n.new("ShaderNode" + x) for x in ("Emission", "BsdfTransparent", "MixShader", "OutputMaterial", "VertexColor")); g = n.new("ShaderNodeMath"); g.operation = "MULTIPLY"; g.name = "guc"; g.inputs[1].default_value = 1
    e.inputs[0].default_value = srgb("#ffc463"); e.inputs[1].default_value = 1.0; a.layer_name = "a"; l.new(a.outputs[0], g.inputs[0]); l.new(g.outputs[0], mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
    N, M = 41, 28; v, c = [], []
    for b in range(M):
        q = b / (M - 1)
        for i in range(N): u = i / (N - 1) * 2 - 1; v.append((xy[0] + u * (3.4 - .6 * q), xy[1], boy * q)); c.append(.34 * math.exp(-(u * 2.3) ** 2) * (.30 + .7 * q) * min(1, (1 - abs(u)) * 4) * min(1, q * boy / 5))
    h = orgu("huzme", v, izgara(M, N, False), m, duz=False); k = h.data.color_attributes.new("a", "FLOAT_COLOR", "POINT"); [setattr(k.data[i], "color", (x, x, x, 1)) for i, x in enumerate(c)]; h.visible_shadow = False
MEKAN = {"oda": oda, "avlu": avlu, "sehir": sehir}

def mekan(ad):
    if ad in MEKAN: return MEKAN[ad]
    import importlib; return getattr(importlib.import_module("mekanlar"), ad)

# ---------- film ----------
class Film:
    def __init__(s, yol): s.f = json.load(open(yol, encoding="utf-8")); s.kurulu = None; s.sure = sum(c["sure"] for c in s.f["cekimler"])
    def bul(s, t):
        for i, c in enumerate(s.f["cekimler"]):
            if t < c["sure"] - 1e-6 or i == len(s.f["cekimler"]) - 1: return i, c, t * c.get("esas", c["sure"]) / c["sure"]
            t -= c["sure"]
    def kur(s, t, tek=False):
        i, c, y = s.bul(t)
        if s.kurulu != i:
            bpy.ops.wm.read_factory_settings(use_empty=True); s.an = mekan(c["mekan"])(**c.get("secenek", {})); s.kurulu = i
            k = bpy.data.cameras.new("kamera"); k.sensor_fit = "VERTICAL"; k.sensor_height = 36; o = bpy.data.objects.new("kamera", k); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
        sc = bpy.context.scene; kt = math.floor(y * 12) / 12                         # kişiler ikişer kare
        for ad, d in c.get("kisiler", {}).items(): kisi(ad, kt, s.f["kisiler"][ad], {k: egri(v, kt) if isinstance(v, list) and v and isinstance(v[0], list) else v for k, v in d.items()})
        cam, kd = sc.camera, c["kamera"]; p, h = V(egri(kd["yer"], y)), V(egri(kd["bak"], y)); cam.location = p; cam.rotation_euler = (h - p).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = egri(kd["mercek"], y) if isinstance(kd["mercek"], list) else kd["mercek"]
        if kd.get("net"): cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (V(kd["net"]) - p).length; cam.data.dof.aperture_fstop = kd.get("diyafram", 2.8)
        if s.an: s.an(y, t)
        tt = t * 7
        for o in bpy.data.objects:                                                    # kandil titrer
            if o.name.startswith("alev_isik"): o.data.energy = 24 * (1 + .09 * math.sin(tt * 1.7) + .06 * math.sin(tt * 3.1 + 1))
        parla = egri(c.get("yildiz", [[0, 1]]), y)
        for j in range(7):
            m = bpy.data.materials.get(f"yildiz{j}")
            if m: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = parla * (.62 + .30 * math.sin(t * (1.3 + .23 * j) + j * 1.9))
        if "huzme" in bpy.data.materials: bpy.data.materials["huzme"].node_tree.nodes["guc"].inputs[1].default_value = egri(c.get("huzme", [[0, 1]]), y)
    def ayar(s, yuzde, ornek):
        sc = bpy.context.scene; r = sc.render; r.engine = "CYCLES"; c = sc.cycles; c.device = "CPU"; c.samples = ornek; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.use_denoising = True; c.max_bounces = 4; c.diffuse_bounces = 2; c.transparent_max_bounces = 6; c.seed = 1
        r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, yuzde; r.use_persistent_data = True; r.image_settings.file_format = "PNG"; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = s.f.get("pozlama", .35)
    def ciz(s, t, yol, yuzde=100, ornek=32): s.kur(t); s.ayar(yuzde, ornek); bpy.context.scene.render.filepath = os.path.abspath(yol); bpy.ops.render.render(write_still=True)
if __name__ == "__main__":
    a = sys.argv; F = Film(a[1]); os.makedirs(CIKTI + "/f", exist_ok=True)
    if a[2] == "kare": F.ciz(float(a[3]), f"{CIKTI}/kare_{a[3]}.png", int(a[4]) if len(a) > 4 else 100, int(a[5]) if len(a) > 5 else 32)
    elif a[2] == "sure": print(round(F.sure * FPS))
    else:
        for n in range(int(a[3]), min(int(a[4]), round(F.sure * FPS))): F.ciz(n / FPS, f"{CIKTI}/f/{n:05d}.png", int(os.environ.get("YUZDE", 100)), int(os.environ.get("ORNEK", 12)))
