"""Âyetin Hikâyesi üslubu (Blender, bpy 5.3.1): yüzsüz, kil/ahşap figür. python sahne.py 1|2|3 <örnek> <yüzde> | klip <ilk> <son>"""
import bpy, math, sys, random
from mathutils import Vector
random.seed(7)
def hexc(h): 
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(((x/12.92) if x<=0.04045 else ((x+0.055)/1.055)**2.4) for x in c)+(1,)
def mat(ad,renk,em=0,gren=.06,puruz=.95,olcek=9):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    b=n["Principled BSDF"]; b.inputs["Roughness"].default_value=puruz
    c=hexc(renk)
    if em:
        b.inputs["Emission Color"].default_value=c; b.inputs["Emission Strength"].default_value=em; b.inputs["Base Color"].default_value=c
    else:
        no=n.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=olcek; no.inputs["Detail"].default_value=6
        co=n.new("ShaderNodeTexCoord"); l.new(co.outputs["Object"],no.inputs["Vector"])
        r=n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.7
        k=1-gren*4; r.color_ramp.elements[0].color=(c[0]*k,c[1]*k,c[2]*k,1); r.color_ramp.elements[1].color=tuple(min(1,x*(1+gren*2)) for x in c[:3])+(1,)
        l.new(no.outputs["Fac"],r.inputs[0]); l.new(r.outputs[0],b.inputs["Base Color"])
        bu=n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.18; l.new(no.outputs["Fac"],bu.inputs["Height"]); l.new(bu.outputs[0],b.inputs["Normal"])
    return m
def obj(ad,v,f,m,duz=True):
    me=bpy.data.meshes.new(ad); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o)
    if m: me.materials.append(m)
    if duz:
        for p in me.polygons: p.use_smooth=True
    return o
def kutu(ad,x,y,z,sx,sy,sz,m,pah=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(scale=True,location=False,rotation=False); o.name=ad
    o.data.materials.append(m); b=o.modifiers.new("b","BEVEL"); b.width=pah; b.segments=3
    return o
def kure(ad,p,r,m,s=(1,1,1),ust=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=r,location=p); o=bpy.context.object; o.scale=s; o.data.materials.append(m)
    for q in o.data.polygons: q.use_smooth=True
    if ust: o.parent=ust
    return o
def torna(ad,prof,m,kivrim=0,sayi=11,ust=None,on=0,N=96):
    """prof: [(yaricap, z, one_kayma)]; kivrim: etekte kumaş kıvrımı"""
    v,f=[],[]; zmax=max(p[1] for p in prof)
    for r,z,k in prof:
        for i in range(N):
            a=2*math.pi*i/N; d=kivrim*max(0,(1-z/zmax))**1.1*(math.sin(sayi*a)+.45*math.sin((sayi*2+1)*a+1.3))
            v.append(((r+d)*math.cos(a),(r+d)*.82*math.sin(a)+k,z))
    for j in range(len(prof)-1):
        for i in range(N): a=j*N+i; b=j*N+(i+1)%N; f.append((a,b,b+N,a+N))
    o=obj(ad,v,f,m); s=o.modifiers.new("s","SUBSURF"); s.levels=s.render_levels=1
    if ust:o.parent=ust
    return o
def kol(ad,nokta,r0,r1,m,ten,ust):
    c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=8; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(nokta)-1)
    for i,(p,bp) in enumerate(zip(nokta,s.bezier_points)):
        bp.co=p; bp.handle_left_type=bp.handle_right_type='AUTO'; t=i/(len(nokta)-1); bp.radius=r0+(r1-r0)*t
    o=bpy.data.objects.new(ad,c); bpy.context.collection.objects.link(o); c.materials.append(m); o.parent=ust
    a,b=Vector(nokta[-2]),Vector(nokta[-1]); d=(b-a).normalized(); kure(ad+"_el",b+d*.05,.056,ten,(1,.85,1.15),ust)
def kisi(ad,p,yon,cubbe,ortu,ten,kadin,kollar,bas_egim=0,one=0,boy=1):
    """Yüz çizilmez: baş düz ten yüzeyidir. yon: z dönüşü (0 = kameraya bakar, -y)."""
    k=bpy.data.objects.new(ad,None); bpy.context.collection.objects.link(k)
    if kadin: pr=[(.50,0,0),(.47,.12,0),(.40,.5,0),(.33,.85,0),(.27,1.05,0),(.27,1.2,0),(.235,1.32,0),(.13,1.4,0),(.08,1.46,0)]
    else: pr=[(.44,0,0),(.42,.12,0),(.37,.5,0),(.32,.85,0),(.28,1.08,0),(.31,1.28,0),(.27,1.4,0),(.13,1.47,0),(.08,1.52,0)]
    torna(ad+"_c",pr,cubbe,.032,11,k)
    zb=1.62 if kadin else 1.70
    bas=bpy.data.objects.new(ad+"_bas",None); bpy.context.collection.objects.link(bas); bas.parent=k; bas.location=(0,0,zb-.12); bas.rotation_euler=(bas_egim,0,0)
    kure(ad+"_y",(0,-.02,.12),.135,ten,(.9,.95,1.15),bas)
    if kadin:
        # örtü: başı saran kabuk + omuza dökülen parça
        o=kure(ad+"_o",(0,.03,.14),.178,ortu,(1,1.05,1.12),bas)
        kure(ad+"_a",(0,-.135,.105),.105,ten,(.86,.5,1.12),bas)
        t=torna(ad+"_s",[(.335,-.52,.03),(.34,-.40,.03),(.315,-.24,.03),(.24,-.10,.03),(.172,.02,.03),(.16,.12,.03)],ortu,0,1,k); t.location=(0,0,zb-.10)
        w=t.modifiers.new("d","DISPLACE"); w.strength=.02
        tx=bpy.data.textures.new("k",'CLOUDS'); tx.noise_scale=.25; w.texture=tx
    else:
        kure(ad+"_t",(0,.0,.17),.155,ortu,(1.02,1.08,.86),bas)
        bpy.ops.mesh.primitive_torus_add(major_radius=.135,minor_radius=.052,location=(0,.0,.20)); h=bpy.context.object; h.data.materials.append(ortu); h.parent=bas; h.rotation_euler=(.12,0,0)
        for q in h.data.polygons:q.use_smooth=True
        sm=mat(ad+"sakal","#6b4a30",gren=.08,olcek=30); kure(ad+"_sk",(0,-.062,.035),.112,sm,(1.0,.82,.72),bas); kure(ad+"_sk2",(0,-.10,-.045),.075,sm,(.85,.7,1.35),bas)
        bpy.ops.mesh.primitive_torus_add(major_radius=.292,minor_radius=.045,location=(0,0,1.0)); h=bpy.context.object; h.scale=(1,.84,1.1); h.data.materials.append(mat(ad+"ks","#d0a765")); h.parent=k
        for q in h.data.polygons:q.use_smooth=True
    for i,n in enumerate(kollar): kol(f"{ad}_k{i}",n,.105,.085,cubbe,ten,k)
    k.location=p; k.rotation_euler=(one,0,yon); k.scale=(boy,)*3
    return k
def isik(t,p,guc,renk,boy=.3,hedef=None,aci=None):
    d=bpy.data.lights.new("i",t); d.energy=guc; d.color=hexc(renk)[:3]
    if t=='AREA': d.size=boy
    elif t!='SUN': d.shadow_soft_size=boy
    if aci: d.spot_size=aci; d.spot_blend=.8
    o=bpy.data.objects.new("i",d); bpy.context.collection.objects.link(o); o.location=p
    if hedef: o.rotation_euler=(Vector(hedef)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def kam(p,h,mm):
    c=bpy.data.cameras.new("k"); c.lens=mm; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new("k",c); bpy.context.collection.objects.link(o); o.location=p
    o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
def gok(ust,alt,guc):
    w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links
    co=n.new("ShaderNodeTexCoord"); s=n.new("ShaderNodeSeparateXYZ"); r=n.new("ShaderNodeValToRGB"); b=n["Background"]
    l.new(co.outputs["Generated"],s.inputs[0]); l.new(s.outputs[2],r.inputs[0]); l.new(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=guc
    r.color_ramp.elements[0].color=hexc(alt); r.color_ramp.elements[1].color=hexc(ust); r.color_ramp.elements[1].position=.55
def yildiz(n,ymin,ymax,xs,zs):
    m=mat("yld","#fff1c9",5)
    for _ in range(n):
        r=random.choice([.012,.014,.018,.03])*1.5; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r,location=(random.uniform(-xs,xs),random.uniform(ymin,ymax),random.uniform(*zs))); bpy.context.object.data.materials.append(m)
def kandil(p):
    kil=mat("kil","#9c5a33"); k=kure("kan",p,.10,kil,(1.25,.9,.55)); kure("ag",(p[0]+.12,p[1],p[2]+.03),.04,kil)
    kure("alev",(p[0]+.13,p[1],p[2]+.12),.035,mat("alv","#ffb347",30),(.7,.7,2))
    isik('POINT',(p[0]+.13,p[1]-.05,p[2]+.22),55,"#ff9a3c",.08)
def ev(x,y,sx,sy,h,m,kapi=None):
    kutu("ev",x,y,h/2,sx,sy,h,m,.09); kutu("kor",x,y,h+.06,sx+.08,sy+.08,.16,m,.06)
    for i in range(int(sx/.35)): 
        bpy.ops.mesh.primitive_cylinder_add(radius=.04,depth=.3,location=(x-sx/2+.2+i*.35,y-sy/2-.08,h-.22),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(hurma)
    if kapi: kutu("p",x+kapi,y-sy/2,.55,.42,.03,1.0,sicak,.02)
def palmiye(x,y,h):
    g=mat("gov","#4a2f1c"); ya=mat("yap","#2f5136")
    bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.085,depth=h,location=(x,y,h/2)); bpy.context.object.data.materials.append(g)
    for i in range(13):
        a=i*2*math.pi/13+random.random()*.3; L=1.25+random.random()*.3; v=[];f=[]
        for j in range(9):
            t=j/8; r=L*t; z=h+.45*math.sin(t*2.2)-.75*t*t; w=.13*math.sin(math.pi*min(1,t*.9+.08))
            for s in(-1,1): v.append((x+r*math.cos(a)-s*w*math.sin(a),y+r*math.sin(a)+s*w*math.cos(a),z-.04*abs(s)))
        for j in range(8): f.append((2*j,2*j+1,2*j+3,2*j+2))
        obj("y",v,f,ya)
def tepe():
    k=mat("tepe","#4b4668",gren=.05,olcek=.4)
    for x,y,a,b,c in [(-9,30,11,4,2.6),(6,33,13,4,3.4),(18,31,9,4,2.4),(-20,34,10,4,3.6)]: kure("tp",(x,y,-.4),1,k,(a,b,c))
def kur():
    global hurma,sicak
    bpy.ops.wm.read_factory_settings(use_empty=True)
    hurma=mat("hurma","#5b3a22"); sicak=mat("sicak","#ff7a1f",1.25)
def yaz(yol,ornek=48,olc=100):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=ornek; s.cycles.use_denoising=True; s.cycles.max_bounces=5
    s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=olc; s.render.filepath=yol; s.render.image_settings.file_format='PNG'
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; bpy.ops.render.render(write_still=True)
def havle(p,yon,kollar,**k): return kisi("havle",p,yon,mat("hc","#1f6f6b"),mat("ho","#c9a24a"),mat("ht","#b97c56",gren=.01),True,kollar,**k)
def evs(p,yon,kollar,**k): return kisi("evs",p,yon,mat("ec","#8e3b2a"),mat("eo","#e6d7b8"),mat("et","#c98a60",gren=.01),False,kollar,**k)
def oda():
    du=mat("duvar","#b98656",gren=.09,olcek=3); ze=mat("zemin","#8a5f3c",gren=.1,olcek=4)
    kutu("z",0,0,-.05,8,8,.1,ze); kutu("sag",2.0,0,1.6,.2,6,3.2,du); kutu("sol",-2.0,0,1.6,.2,6,3.2,du)
    kutu("a1",-1.55,2.2,1.6,1.3,.2,3.2,du); kutu("a2",1.0,2.2,1.6,2.0,.2,3.2,du); kutu("a3",-.45,2.2,2.6,1.0,.2,1.25,du)
    kutu("tv",0,0,3.2,4.4,6,.15,hurma)
    for i in range(7):
        bpy.ops.mesh.primitive_cylinder_add(radius=.075,depth=4.2,location=(0,-2+i*.68,3.03),rotation=(0,math.pi/2,0)); bpy.context.object.data.materials.append(hurma)
    has=mat("hasir","#c79a55",gren=.12,olcek=22); kutu("h",.1,.3,.02,2.6,2.0,.035,has,.01)
    kutu("nis",1.0,2.13,1.62,.62,.12,.72,mat("nisk","#6e4527"),.03)
    kil=mat("kl","#a5623a"); torna("testi",[(.02,0,0),(.13,.01,0),(.2,.16,0),(.18,.32,0),(.08,.43,0),(.075,.5,0),(.1,.54,0)],kil).location=(1.5,1.6,0)
    kandil((.95,2.0,1.36))
def s1():
    kur(); oda(); gok("#0d1b3d","#24406e",.5); yildiz(14,6,9,3,(1.5,6))
    evs((-.60,.55,0),math.radians(62),[[(-.27,-.02,1.32),(-.40,-.12,1.08),(-.26,-.36,1.0)],[(.27,-.02,1.32),(.37,-.26,1.36),(.27,-.60,1.46)]],one=0)
    havle((.66,.75,0),math.radians(-38),[[(-.24,-.03,1.22),(-.32,-.2,1.0),(-.1,-.33,1.12)],[(.24,-.03,1.22),(.32,-.2,1.0),(.1,-.33,1.12)]],bas_egim=-.0+.28)
    isik('AREA',(-1.2,-2.8,2.7),130,"#ffc793",2.4,(0,.6,1)); isik('AREA',(-.45,2.9,1.7),120,"#7fa8ea",1,(-.2,0,.9))
    kam((.02,-4.6,1.5),(.02,.5,1.22),42)
def s2_kollar(t):
    """t: 0 eller göğüste, 1 eller duada kalkık"""
    k=bpy.data.objects["havle"]
    for o in [o for o in bpy.data.objects if o.name.startswith("havle_k")]: bpy.data.objects.remove(o,do_unlink=True)
    a=[(.24,-.03,1.22),(.36,-.16,1.02),(.13,-.36,1.14)]; b=[(.24,-.03,1.22),(.46,-.12,1.18),(.50,-.26,1.55)]
    p=[tuple(x+(y-x)*t for x,y in zip(u,w)) for u,w in zip(a,b)]
    for i,yon in enumerate((-1,1)): kol(f"havle_k{i}",[(yon*x,y,z) for x,y,z in p],.105,.085,bpy.data.materials["hc"],bpy.data.materials["ht"],k)
    bpy.data.objects["havle_bas"].rotation_euler[0]=.22-.64*t
def s2():
    kur(); gok("#0a1638","#3a4f86",.75); ku=mat("kum","#9b7048",gren=.08,olcek=2); ker=mat("ker","#a77848",gren=.09,olcek=3)
    kutu("z",0,4,-.05,40,40,.1,ku); yildiz(95,16,20,7,(2.5,15))
    ev(-2.3,4.2,2.2,2,2.0,ker,.4); ev(2.5,5.0,2.4,2,2.4,ker,-.4); ev(.2,8,2.6,2,1.9,ker,.2); palmiye(1.55,6.6,3.4); palmiye(-1.3,7.2,2.9)
    havle((0,.4,-.035),math.radians(168),[[(-.24,-.03,1.22),(-.46,-.12,1.18),(-.50,-.26,1.55)],[(.24,-.03,1.22),(.46,-.12,1.18),(.50,-.26,1.55)]],bas_egim=-.42)
    kure("ay",(2.4,22,13.6),.8,mat("ay","#ffe9b0",1.6)); tepe(); isik('SPOT',(.5,3.2,7.5),1500,"#ffe6b0",.5,(0,.3,.8),.5); isik('SUN',(3,-2,6),1.5,"#9db8f0",.1,(0,2,0)); isik('AREA',(-2,-3,2.2),110,"#ffb47c",2.5,(0,.4,1))
    kam((-.15,-4.9,1.0),(.05,2.2,2.05),36)
def s3():
    kur(); gok("#081233","#4a4f8a",.8); ku=mat("kum","#8f6844",gren=.08,olcek=2); ker=mat("ker","#a77848",gren=.09,olcek=3)
    kutu("z",0,10,-.05,60,60,.1,ku); yildiz(120,24,28,9,(4,24))
    for x,y,sx,h,k in [(-2.6,3,2.2,1.7,.3),(2.4,2.6,2.0,1.5,-.3),(-1.2,6,2.0,2.1,.2),(2.6,6.4,2.4,1.9,-.5),(.6,8.6,2.4,1.8,.3),(-3.6,8.4,2.2,2.2,.4),(4.4,9.6,2.4,2.0,-.4),(-1.6,11.5,2.6,1.7,.3),(1.9,12.4,2.6,2.2,.2)]: ev(x,y,sx,1.8,h,ker,k)
    for a in [(-3.9,5.4,3.3),(.9,5,2.7),(3.9,7.8,3.5),(-.3,9.9,3.1)]: palmiye(*a)
    m=bpy.data.materials.new("h"); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); l=m.node_tree.links
    e=n.new("ShaderNodeEmission"); e.inputs[0].default_value=hexc("#ffe0a0"); e.inputs[1].default_value=1.3
    t=n.new("ShaderNodeBsdfTransparent"); mx=n.new("ShaderNodeMixShader"); o=n.new("ShaderNodeOutputMaterial"); at=n.new("ShaderNodeVertexColor"); at.layer_name="a"
    l.new(at.outputs[0],mx.inputs[0]); l.new(t.outputs[0],mx.inputs[1]); l.new(e.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0])
    N,M=32,24; v=[];f=[];al=[]
    for b in range(M+1):
        q=b/M; z=24*q; W=2.0-1.1*q
        for a in range(N+1):
            u=a/N*2-1; v.append((u*W,7.3,z)); al.append(.62*math.exp(-(u*2.4)**2)*(.35+.65*q)*min(1,(1-abs(u))*4)*min(1,z/1.5))
    for b in range(M):
        for a in range(N): k=b*(N+1)+a; f.append((k,k+1,k+N+2,k+N+1))
    hz=obj("huz",v,f,m); ca=hz.data.color_attributes.new("a",'FLOAT_COLOR','POINT')
    for k,x in enumerate(al): ca.data[k].color=(x,x,x,1)
    hz.visible_shadow=False; tepe()
    isik('SPOT',(0,7,16),5200,"#ffdf9a",.6,(0,7.2,0),.33); isik('SUN',(4,-4,8),1.7,"#9db8f0",.1,(0,6,0)); isik('AREA',(-3,-3,4),260,"#ffb47c",3,(0,4,0))
    kam((0,-5.6,4.3),(0,7,4.6),32)
def klip(bas,son,adim=2):
    s2(); c=bpy.context.scene.camera; c0=c.location.copy()
    sc=bpy.context.scene; sc.render.use_persistent_data=True
    for f in range(bas,son):
        t=f/71; u=min(1,max(0,(t-.12)/.55)); u=u*u*(3-2*u); s2_kollar(u)
        e=t*t*(3-2*t); c.location=c0+Vector((.15*e,.75*e,-.12*e)); h=Vector((.05,2.2,1.55+.65*e)); c.rotation_euler=(h-c.location).to_track_quat('-Z','Y').to_euler()
        yaz(f"f/{f:03d}.png",14,67)
if __name__=="__main__":
    n=sys.argv[1]
    if n=="klip": klip(int(sys.argv[2]),int(sys.argv[3]))
    else: globals()["s"+n](); yaz(f"k{n}.png",int(sys.argv[2]),int(sys.argv[3]))
