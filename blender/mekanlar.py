"""İkinci mekân takımı: anlamı kişiyle değil nesne ve ışıkla taşıyan sahneler. Mekân işlevi isteğe bağlı bir 'an(y, t)' işlevi döndürür:
y çekim içi saniye, t film saniyesi; nesneler onunla canlanır. Çekimdeki "secenek" sözlüğü mekâna aktarılır."""
import bpy, math, random
from mathutils import Matrix, Vector as V
from sablon import (ara, boru, egri, ev, gokyuzu, isik, izgara, kandil, kol, kure, kutu, mat, orgu, palmiye, srgb, tepeler, torna, yildizlar, yumusak)

def bos(ad, *n):
    k = bpy.data.objects.new(ad, None); bpy.context.scene.collection.objects.link(k)
    for o in n: o.parent = k
    return k
def yeni(islev):
    """islev çalışırken eklenen nesneleri tek köke bağlar."""
    once = set(bpy.data.objects); islev(); return bos("kok", *[o for o in bpy.data.objects if o not in once])
def maden(renk, puruz=.28, metal=1):
    ad = f"maden-{renk}-{puruz}-{metal}"
    if ad in bpy.data.materials: return bpy.data.materials[ad]
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = srgb(renk); b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = puruz; return m

def kapilar(yanan=3):
    """Çölde arka arkaya üç kapı; her biri bir öncekinden karanlık."""
    gokyuzu("lacivert", "safak", .6); yildizlar(110, 60, 26, 7, 46); kutu("zemin", (0, 20, -.05), (90, 90, .1), mat("kum", "zemin"), 0); d = mat("kerpic", "duvar")
    for x, y, a, b, c in [(-16, 60, 20, 5, 4), (18, 62, 24, 5, 5)]: kure("tepe", (x, y, -.5), 1, mat("gece", "zemin"), None, (a, b, c))
    for i, (g, r) in enumerate(((95, "#ffb866"), (60, "#ff8a3c"), (26, "#d8402a"))):
        y = 4 + i * 5.2; kutu("kapi", (0, y, 1.95), (4.6, .7, 3.9), d, .07, oyuk=[((0, y, -.02), (1.7, 1.4, 2.95), True)]); kutu("basluk", (0, y, 3.95), (4.9, .95, .2), d, .05)
        for x in (-1.5, 1.5): kutu("sutun", (x, y - .42, 1.5), (.34, .2, 3.0), d, .05)
        if i < yanan: isik("POINT", (0, y + .1, 2.5), g, r, .15); isik("AREA", (0, y - 1.6, 3.2), g * .7, r, .8, (0, y, 1.2))
    for i in range(60):
        rnd = random.Random(i); x = rnd.choice((-1, 1)) * rnd.uniform(1.0, 5); kure("tas", (x, rnd.uniform(-3, 18), 0), rnd.uniform(.03, .10), mat("kerpic", "duvar"), None, (1.3, 1, .7))
    isik("SUN", (4, -5, 7), .8, "#9db6f2", .03, (0, 5, 0)); isik("AREA", (-3, -3, 3), 70, "#ffc48c", 2.5, (0, 3, .8))

def _masa(arka="#5b3524"):
    gokyuzu("#4a3a34", "#2a2230", .55); kutu("masa", (0, .1, -.05), (3.6, 2.4, .1), mat("ahsap", "ahsap"), .02); kutu("duvar", (0, 1.5, 1.2), (6, .2, 4), mat(arka, "duvar"), 0)
def _mum(x, y, h=.42):
    g = torna("mum", [(0, 0), (.055, 0), (.056, .1), (.054, h - .01), (.04, h), (0, h - .012)], mat("#ead9b4", "kil"), (0, 0, 0)); g.location = (x, y, .02); torna("tabak", [(0, 0), (.09, .004), (.13, .022)], maden("#b98a3c", .35), (x, y, 0))
    a = boru("alev", [(0, 0, 0), (.002, 0, .035), (0, 0, .085)], lambda t: .016 * (1 - t) ** .6 + .002, mat("#ffb14a", parlak=16), N=12); f = boru("fitil", [(0, 0, -.02), (0, 0, .012)], .004, mat("#1a1208"), N=8); L = isik("POINT", (x, y - .06, h + .1), 9, "#ff9f45", .03, ad="mum_isik"); return g, a, f, L
def masa(ne="dunya", mum=((0, 1), (6, .4)), sonme=None, don=((0, 0), (5, 180))):
    _masa(); an = []; rnd = random.Random(4)
    g, a, f, L = _mum(.42 if ne != "dunya" else .30, .42); h = .42; alt = mat("altin")
    def yan(y, t):
        k = egri(mum, y); s = 1 if sonme is None else 1 - yumusak((y - sonme) / .35); g.scale = (1, 1, k); z = .02 + h * k
        a.location = (g.location.x + .003 * math.sin(t * 9), g.location.y, z + .008); a.scale = (max(.001, s),) * 2 + (max(.001, s * (1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 21))),); f.location = (g.location.x, g.location.y, z); L.location.z = z + .09; L.data.energy = 9 * max(.0, s) * (1 + .07 * math.sin(t * 11) + .05 * math.sin(t * 19))
    an.append(yan); isik("AREA", (-1.1, -1.1, 1.5), 34, "#ffd09a", 1.3, (0, .2, .1)); isik("AREA", (1.3, .7, 1.3), 16, "#7f9ae6", .8, (0, .2, .1)); isik("AREA", (0, .3, 2.0), 12, "#ffe0b8", 1.6, (0, .2, 0))
    if ne == "dunya":
        al = maden("#e0a63a", .24)
        for i in range(120):
            r = .30 * rnd.random() ** .6; b = rnd.uniform(0, 6.28); z = max(.008, (.20 - r * .62) * rnd.random()); p = torna("sikke", [(.0, 0), (.036, .0), (.038, .003), (.036, .006), (0, .006)], al, N=20); p.location = (-.16 + r * math.cos(b), .22 + r * .8 * math.sin(b), z); p.rotation_euler = (rnd.uniform(-.5, .5) * (z > .012), rnd.uniform(-.5, .5) * (z > .012), b)
        torna("kadeh", [(0, 0), (.075, .004), (.03, .03), (.018, .08), (.022, .13), (.07, .17), (.088, .24), (.082, .29)], al, (-.52, .40, 0)); torna("kase", [(0, 0), (.08, .004), (.16, .06), (.20, .13)], maden("#a65a34", .4), (.02, .62, 0))
        for i in range(9): kure("uzum", (.02 + .10 * math.cos(i * 2.4), .62 + .09 * math.sin(i * 2.4), .13 + .02 * (i % 3)), .042, maden("#5a1f3c", .3, 0))
    if ne == "zehir":
        torna("kase", [(0, 0), (.07, .004), (.09, .02), (.19, .09), (.235, .19), (.225, .195), (.18, .10), (.02, .04)], maden("#8d5a2e", .35), (-.08, .16, 0)); si = maden("#1f3d12", .05, 0); s = torna("sivi", [(.001, .15), (.1, .15), (.205, .15)], si, (-.08, .16, 0)); si.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = srgb("#3c7a20"); si.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .06
        isik("POINT", (-.08, .10, .30), .5, "#8fd05a", .05); ko = yeni(lambda: kol("el1", (.72, -.74, .55), (.25, -.20, .30), mat("#7a4a2c"), mat("ten", "ten"), None, (0, 0, -1), (.3, -.3, .6), .075, .5))
        an.append(lambda y, t: setattr(ko, "location", V(egri([[0, [.40, -.30, .06]], [1.0, [.34, -.26, .06]], [4.6, [-.24, .02, .04]]], y))))
    if ne == "elma":
        al = maden("#e3a02c", .22); R, N = 120, 192; v = []; cu = []
        def yuzey(j, i, s=1): b, q = math.pi * j / (R - 1), 2 * math.pi * i / N; r = .20 * (1 - .10 * math.cos(b) ** 8 * 3.2) * (1 + .02 * math.cos(5 * q) * math.sin(b)) * s; return V((r * math.sin(b) * math.cos(q) * 1.06, r * math.sin(b) * math.sin(q) * 1.06, r * math.cos(b) * .95 - .05 * math.exp(-(b / .28) ** 2)))
        def cur(j, i): b, q = math.pi * j / (R - 1), 2 * math.pi * i / N; d = math.hypot((q - math.pi / 2) / .95, (b - 1.55) / .72); return d + .10 * math.sin(5 * q + 3 * b) + .07 * math.sin(11 * b - 7 * q)
        for j in range(R):
            for i in range(N): d = cur(j, i); v.append(yuzey(j, i, 1 - .20 * yumusak((.95 - d) / .8))); cu.append(min(1.5, d))
        e = orgu("elma", v, [q[::-1] for q in izgara(R, N)], al); e2 = e; k_ = e.data.color_attributes.new("a", "FLOAT_COLOR", "POINT"); [setattr(k_.data[i], "color", (d, d, d, 1)) for i, d in enumerate(cu)]; n, l = al.node_tree.nodes, al.node_tree.links; vc = n.new("ShaderNodeVertexColor"); vc.layer_name = "a"; bs = n["Principled BSDF"]
        for g_, r0, r1 in (("Base Color", (.018, .009, .005, 1), srgb("#e3a02c")), ("Metallic", (0, 0, 0, 1), (1, 1, 1, 1)), ("Roughness", (.85, .85, .85, 1), (.22, .22, .22, 1))): rp = n.new("ShaderNodeValToRGB"); q0, q1 = rp.color_ramp.elements; q0.position, q1.position = .90, 1.0; q0.color, q1.color = r0, r1; l.new(vc.outputs[0], rp.inputs[0]); l.new(rp.outputs[0], bs.inputs[g_])
        no = n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 40; no.inputs["Detail"].default_value = 6; bu = n.new("ShaderNodeBump"); bu.inputs["Distance"].default_value = .015; iv = n.new("ShaderNodeMath"); iv.operation = "LESS_THAN"; iv.inputs[1].default_value = .93; l.new(vc.outputs[0], iv.inputs[0]); l.new(iv.outputs[0], bu.inputs["Strength"]); l.new(no.outputs["Fac"], bu.inputs["Height"]); l.new(bu.outputs[0], bs.inputs["Normal"])
        sp = boru("sap", [(0, 0, .13), (.01, 0, .20), (.035, 0, .26)], .008, mat("ahsap", "ahsap"), N=10); kk = bos("elma_kok", e, sp); kk.location = (-.06, .16, .235); torna("ayakli", [(0, 0), (.12, .004), (.04, .02), (.03, .035), (.16, .045), (.21, .06)], maden("#c9953c", .3), (-.06, .16, 0))
        an.append(lambda y, t: setattr(kk, "rotation_euler", (0, 0, math.radians(egri(don, y)))))
    if ne == "sayfa":
        N = 24; v = [(-.21 + .42 * i / N, .30 * (j * 2 - 1) * .5 * 2 * .5, .012 + .030 * math.sin(math.pi * i / N) ** 2 + .012 * (i / N) ** 4) for j in range(2) for i in range(N + 1)]; ka = mat("#f1e2bd", "kil"); s = orgu("sayfa", v, [(i, i + 1, i + N + 2, i + N + 1) for i in range(N)], ka, kalin=.003); s.location = (-.16, .22, 0); s.rotation_euler[2] = .22
        for k in (.10, -.10, .0, .05, -.05): b = boru("satir", [(-.15 + .30 * i / 20, k * 1.05, .046 * math.sin(math.pi * (.14 + .72 * i / 20)) ** 1.3 - .001 + .004 * math.sin(i * 2.1 + k * 40) * 0 + .006) for i in range(21)], .0022, mat("#6b4a2a"), N=6); b.location = s.location; b.rotation_euler = s.rotation_euler
        k = yeni(lambda: kilic()); k.location = (.22, -.20, .02); k.rotation_euler = (math.radians(90), 0, math.radians(-98)); isik("SPOT", (-.4, -.2, 1.7), 26, "#ffe2ae", .1, (-.16, .22, 0), 26)
    return lambda y, t: [f_(y, t) for f_ in an]
def kilic(L=.86):
    c = maden("#c9d0d8", .2); v, n = [], 18
    for i in range(n + 1): u = i / n; w = .024 * (1 - u ** 7); v += [(-w + .02 * u * u, 0, u * L), (.02 * u * u, .005, u * L), (w + .02 * u * u, 0, u * L), (.02 * u * u, -.005, u * L)]
    orgu("namlu", v, [(4 * i + a, 4 * i + (a + 1) % 4, 4 * i + 4 + (a + 1) % 4, 4 * i + 4 + a) for i in range(n) for a in range(4)], c, duz=False); boru("balcak", [(-.09, 0, 0), (0, 0, -.006), (.09, 0, 0)], .013, maden("#c9953c", .3), N=12); boru("kabza", [(0, 0, -.01), (0, 0, -.15)], .017, mat("#3a2215", "sakal"), N=12); kure("topuz", (0, 0, -.165), .025, maden("#c9953c", .3))

def kapi(cift=False):
    """Karanlık duvarda ışığa açılan kapı; cift=True: solda ışıklı, sağda karanlık kapı."""
    gokyuzu("lacivert", "gece", .28); kutu("zemin", (0, 4, -.05), (24, 24, .1), mat("kum", "zemin"), 0); d = mat("#8a5f3c", "duvar"); xs = (-1.25, 1.25) if cift else (0,)
    kutu("duvar", (0, 3, 2.4), (14, .5, 4.8), d, .04, oyuk=[((x, 3, -.02), (1.35, 1.2, 2.6), True) for x in xs]); kutu("isikli", (xs[0] - (1.4 if cift else 0), 5.4, 1.6), (4.0 if not cift else 5.0, .05, 4), mat("#ffd58a", parlak=2.6), 0); kutu("ayrac", (0, 4.6, 1.6), (.1, 2.6, 4.2), d, 0) if cift else None
    isik("AREA", (xs[0], 4.9, 1.9), 260, "#ffc878", 1.3, (xs[0], 0, .2)); isik("AREA", (-2.5, -3.5, 3), 34, "#8fa9e6", 2, (0, 1, 1))
    if cift: kutu("kara", (1.25, 5.4, 1.6), (2.2, .05, 4), mat("#120d14"), 0); isik("POINT", (1.25, 3.9, 1.9), 34, "#c22a1e", .25); isik("AREA", (2.2, -2.6, 2.4), 46, "#b9a4d8", 1.5, (1.1, 1.5, 1.2))
    torna("testi", [(0, 0), (.12, .005), (.19, .13), (.185, .28), (.09, .40), (.07, .46), (.10, .51)], mat("kil", "kil"), (-2.6 if cift else 1.5, 2.3, 0))

def mescit():
    """Hurma gövdesi direkli, hasır döşeli ilk dönem mescidi; önde abdest suyu."""
    gokyuzu("lacivert", "safak", .5); yildizlar(80, 24, 10, 3, 14); kutu("zemin", (0, 5, -.05), (16, 18, .1), mat("kum", "zemin"), 0); kutu("hasir", (0, 4.2, .012), (5.4, 5.6, .024), mat("#c9a262", "hasir"), .008); d = mat("kerpic", "duvar"); a = mat("ahsap", "ahsap")
    kutu("kible", (0, 7.6, 1.7), (9, .4, 3.4), d, .05)
    for x in (-2.2, 2.2):
        for y in (1.9, 4.2, 6.5): boru("direk", [(x + .03 * math.sin(i), y, i * .34) for i in range(10)], lambda t: .15 - .02 * t + .010 * math.sin(50 * t), a, N=16); boru("hatil", [(-3.4, y, 3.12), (3.4, y, 3.12)], .09, a, N=12)
    for i in range(15): boru("dal", [(-3.3 + i * .47, 1.5, 3.25), (-3.25 + i * .47, 7.4, 3.25)], .06, mat("#5d6a3a", "ahsap"), N=8)
    kandil((-2.2, 6.3, 1.75), 40); isik("POINT", (1.7, 6.3, 2.5), 34, "#ffb066", .25); isik("POINT", (-1.7, 6.3, 2.5), 34, "#ffb066", .25); isik("AREA", (-2.5, -2.5, 2.6), 90, "#ffc48c", 1.6, (0, 2, .7)); isik("AREA", (3, 0, 4), 45, "#8fa9e6", 2, (0, 3, .5))
    torna("legen", [(0, 0), (.16, .005), (.27, .05), (.33, .13), (.315, .135), (.26, .07), (.02, .03)], maden("#b0713c", .32), (-.42, -.75, 0)); su = maden("#7fa9c9", .03, .3); torna("su", [(.001, .105), (.15, .105), (.29, .105)], su, (-.42, -.75, 0)); torna("ibrik", [(0, 0), (.09, .005), (.15, .10), (.14, .22), (.06, .33), (.05, .40), (.075, .44)], maden("#b0713c", .32), (.12, -.62, 0))
    al = [torna("halka", [(1, 0), (1.03, .02), (1.06, 0)], su) for _ in range(3)]; dm = kure("damla", (0, 0, 0), .014, su)
    def an(y, t):
        for i, h in enumerate(al): u = ((y * .7 + i / 3) % 1); h.location = (-.42, -.75, .1055); h.scale = (.02 + .24 * u, .02 + .24 * u, .12 * (1 - u))
        u = (y * 2.1) % 1; dm.location = (-.42, -.75, .62 - .515 * u * u)
    return an

def golge():
    """Adamın kendi gölgesi duvarda ondan büyük: içindeki düşman."""
    gokyuzu("lacivert", "lacivert", .10); kutu("zemin", (0, 1, -.05), (14, 14, .1), mat("kum", "zemin"), 0); kutu("duvar", (0, 3.4, 2.6), (12, .3, 5.4), mat("#b98a5c", "duvar"), 0); isik("SPOT", (-.9, -3.0, .22), 900, "#ff9a48", .03, (.15, 1.4, 1.5), 75); isik("AREA", (2.5, -2, 3), 10, "#6f8fe0", 2, (0, 1, 1)); kandil((-.98, -2.2, 0), 1)

def pencere():
    """Gece bir evin ışıklı penceresi; duvar dibinde dinlenen yerler."""
    gokyuzu("lacivert", "safak", .5); yildizlar(110, 30, 12, 3.5, 24); tepeler(); kutu("zemin", (0, 8, -.05), (60, 60, .1), mat("kum", "zemin"), 0); d = mat("kerpic", "duvar")
    kutu("ev", (0, 5, 1.35), (4.4, 3.2, 2.7), d, .07, oyuk=[((-.2, 3.4, 1.35), (.62, .7, .72), True)]); kutu("korkuluk", (0, 5, 2.75), (4.55, 3.35, .15), d, .05); kutu("ic", (-.2, 3.70, 1.7), (.7, .02, .9), mat("#ffb14a", parlak=1.6), 0); isik("AREA", (-.2, 3.36, 1.75), 40, "#ffb45e", .5, (-.2, 0, .3))
    for i in range(9): boru("hatil", [(-2 + i * .5, 3.5, 2.42), (-2 + i * .5, 3.2, 2.41)], .045, mat("ahsap", "ahsap"), N=12)
    ev(-4.6, 5.4, 2.3, 2.2, 2.0, .45, isikli=False); ev(4.9, 6.2, 2.5, 2.2, 2.3, -.5, isikli=False); palmiye(2.9, 4.4, 3.4, 2); palmiye(-2.9, 7.6, 3.7, 5); isik("SUN", (3, -2, 6), 1.1, "#9db6f2", .03, (-.6, 2, 0)); isik("AREA", (-3, -3, 2.4), 32, "#8fa9e6", 2.2, (0, 2, .8))

def toprak(basla=1.6):
    """Ölü toprağa yağmur iner, filiz çıkar."""
    gokyuzu("#2b3a63", "#c98a5e", .75); m = mat("#7d5433", "zemin", ad="catlak"); n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; vo = n.new("ShaderNodeTexVoronoi"); vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = 3.2; l.new(n["Texture Coordinate"].outputs["Object"], vo.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (.012, .006, .003, 1); r.color_ramp.elements[1].position = .055; r.color_ramp.elements[1].color = srgb("#8a5f3a"); l.new(vo.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"]); bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .9; bu.inputs["Distance"].default_value = .05; l.new(r.outputs[0], bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"])
    kutu("zemin", (0, 5, -.05), (30, 30, .1), m, 0)
    for x, y, a, c, e in [(-7, 26, 10, 3, 2.2), (8, 27, 12, 3, 2.8)]: kure("tepe", (x, y, -.4), 1, mat("#5a4a5e", "zemin"), None, (a, c, e))
    ye = mat("#5fa63c"); rnd = random.Random(7); F = []
    for i in range(46):
        x, y = rnd.uniform(-1.5, 1.5), rnd.uniform(-1.3, 3.2); H = rnd.uniform(.16, .30) * (1.35 if i == 0 else 1); x, y = (0, -.75) if i == 0 else (x, y)
        def filiz():
            boru("dal", [(0, 0, 0), (.01, 0, H * .5), (0, .008, H)], lambda t: .009 - .004 * t, ye, N=8)
            for s in (-1, 1): v = [(s * u * .11, w * .030 * math.sin(math.pi * min(1, u * .94 + .06)), H - .012 + .075 * u - .05 * u * u - .010 * abs(w)) for u in [j / 8 for j in range(9)] for w in (-1, 0, 1)]; orgu("yaprak", v, [(3 * j + a, 3 * j + a + 1, 3 * j + a + 4, 3 * j + a + 3) for j in range(8) for a in (0, 1)], ye, kalin=.004)
        k = yeni(filiz); k.location = (x, y, 0); k.rotation_euler[2] = rnd.uniform(0, 6.28) if i else .15; F.append((k, basla + (0 if i == 0 else rnd.uniform(.3, 2.2)), rnd.uniform(0, 6)))
    ym = mat("#a9c4ea", parlak=.35); Y = []
    for i in range(150): x, y = rnd.uniform(-2.4, 2.4), rnd.uniform(-1.5, 5); o = boru("yagmur", [(0, 0, 0), (0, 0, .16)], .0028, ym, N=5); Y.append((o, x, y, rnd.random()))
    isik("SUN", (-5, 6, 3.2), 2.6, "#ffb877", .05, (0, 0, 0)); isik("AREA", (2.5, -3, 3), 60, "#9db6f2", 2.5, (0, .5, 0))
    def an(y, t):
        for k, b_, f in F: s = yumusak((y - b_) / 1.7); k.scale = (max(.001, s),) * 3; k.rotation_euler[1] = .05 * math.sin(t * 2 + f)
        dur = 1 - yumusak((y - 3.4) / 1.4)
        for o, x, q, f in Y: u = (y * 1.9 + f) % 1; o.location = (x, q, 4.2 * (1 - u)); o.hide_render = f > dur or y < .1
    return an
