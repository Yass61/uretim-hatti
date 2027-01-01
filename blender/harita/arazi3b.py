import sys,json,math;import os;B_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B_]+([os.environ['BPY']] if os.environ.get('BPY') else [])
import bpy,numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wc
from yol import *
z=np.load(B_+'/arazi.npz');LA0,LA1,LO0,LO1,R=z['b'];h=z['h'].astype(float);kara=z['kara'];den=z['den'].astype(float)
H,W=h.shape;K=math.cos(math.radians(23.6));ABA=13/111000
def dun(lo,la):return ((lo-38.8)*K,(la-23.6))
def yuk(lo,la):
    i=min(H-1,max(0,int((LA1-la)/R)));j=min(W-1,max(0,int((lo-LO0)/R)));return h[max(0,i-2):i+3,max(0,j-2):j+3].max()*ABA
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
la=LA1-(np.arange(H)+.5)*R;lo=LO0+(np.arange(W)+.5)*R
X,Y=np.meshgrid((lo-38.8)*K,la-23.6);Z=np.where(kara,h*ABA+.0012,-.006)
v=np.c_[X.ravel(),Y.ravel(),Z.ravel()]
i=np.arange(H*W).reshape(H,W);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('a');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype('i4'));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4,dtype='i4'))
me.update(calc_edges=True);me.shade_smooth()
from scipy import ndimage as nd
rng=np.random.default_rng(1);fb=sum(nd.zoom(rng.standard_normal((int(H/s)+2,int(W/s)+2)),s,order=3)[:H,:W]*a for s,a in((64,1),(24,.6),(9,.4),(3,.25)))
def kar(a,b,t):return a+(b-a)*np.clip(t,0,1)[...,None]
C=lambda *c:(np.array(c)/255.)**2.2
gy,gx=np.gradient(h,R*111000);eg=np.hypot(gx,gy);cuk=nd.gaussian_filter(h,5)-h
r=kar(C(222,196,150),C(196,152,104),(h+fb*70)/420);r=kar(r,C(150,104,74),(h+fb*110-420)/700);r=kar(r,C(112,80,64),(h+fb*120-1100)/900)
r=kar(r,C(104,74,58),(eg-.05)*7);r=kar(r,C(214,184,138),cuk/90)
k2=np.ones((H,W,4),'f4');k2[...,:3]=np.clip(r*(1+fb[...,None]*.05),0,1)
at=me.color_attributes.new('renk','FLOAT_COLOR','POINT');at.data.foreach_set('color',k2.ravel())
def mat(ad,f):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;f(n,n.nodes['Principled BSDF']);return m
def fa(n,b):
    a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='renk';n.links.new(a.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95
    b.inputs['Specular IOR Level'].default_value=.1
me.materials.append(mat('arazi',fa));o=bpy.data.objects.new('arazi',me);S.collection.objects.link(o)
# deniz: kıyıda açık, açıkta koyu
dm=bpy.data.meshes.new('d');st=4;ii=np.arange(len(la[::st])*len(lo[::st])).reshape(len(la[::st]),-1)
dv=np.c_[X[::st,::st].ravel(),Y[::st,::st].ravel(),np.zeros(ii.size)];ff=np.stack([ii[:-1,:-1],ii[1:,:-1],ii[1:,1:],ii[:-1,1:]],-1).reshape(-1,4)
dm.from_pydata(dv.tolist(),[],ff.tolist());q=nd.gaussian_filter(den,1.5)[::st,::st]
c=kar(C(112,186,180),C(34,108,126),q/16);c=kar(c,C(12,54,84),(q-10)/70);c4=np.ones(c.shape[:2]+(4,),'f4');c4[...,:3]=c
a2=dm.color_attributes.new('renk','FLOAT_COLOR','POINT');a2.data.foreach_set('color',c4.ravel())
def fd(n,b):
    fa(n,b);b.inputs['Roughness'].default_value=.28;b.inputs['Specular IOR Level'].default_value=.45
    nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=90;bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.05;n.links.new(nz.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],b.inputs['Normal'])
dm.materials.append(mat('deniz',fd));S.collection.objects.link(bpy.data.objects.new('deniz',dm))
# yollar
YR={}
for ad in YOL:
    P=egri(ad,500);zz=np.array([yuk(*p) for p in P]);zz=nd.gaussian_filter1d(nd.maximum_filter1d(zz,7),2)+.010
    cu=bpy.data.curves.new(ad,'CURVE');cu.dimensions='3D';sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
    pts=np.array([(*dun(*p),t) for p,t in zip(P,zz)]);sp.points.foreach_set('co',np.c_[pts,np.ones(len(P))].ravel())
    cu.bevel_depth=.0105;cu.bevel_resolution=3;cu.bevel_factor_mapping_end='SPLINE'
    rn=C(*YOL[ad]['renk'])
    def fy(n,b,rn=rn):b.inputs['Base Color'].default_value=(*rn,1);b.inputs['Emission Color'].default_value=(*rn,1);b.inputs['Emission Strength'].default_value=.9;b.inputs['Roughness'].default_value=.6
    cu.materials.append(mat(ad,fy));ob=bpy.data.objects.new(ad,cu);S.collection.objects.link(ob);YR[ad]=(ob,pts)
g=bpy.data.lights.new('g','SUN');g.energy=4.3;g.angle=.02;g.color=(1,.86,.68);go=bpy.data.objects.new('g',g);go.rotation_euler=(math.radians(58),0,math.radians(52));S.collection.objects.link(go)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.74,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
cm=bpy.data.cameras.new('c');cm.lens=50;cm.sensor_fit='VERTICAL';cm.sensor_height=36;co=bpy.data.objects.new('c',cm);S.collection.objects.link(co);S.camera=co
def kam(t):
    u=np.array([0,3.4,5.6,10.]);e=lambda *a:float(PchipInterpolator(u,a)(t))
    hd=Vector((e(-.04,.08,.20,.16),e(.62,.28,-.12,-.22),0));uz=e(3.9,4.2,5.9,6.5);eg=math.radians(e(62,60,63,66));yn=math.radians(e(-9,-6,-1,2))
    co.location=hd+Vector((math.sin(yn)*math.cos(eg),-math.cos(yn)*math.cos(eg),math.sin(eg)))*uz
    co.rotation_euler=(hd-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';cy=S.cycles;cy.samples=int(sys.argv[sys.argv.index('-s')+1]) if '-s' in sys.argv else 12;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=3;cy.use_adaptive_sampling=True
S.render.use_persistent_data=True
OL=float(os.environ.get('OLCEK','1'));S.render.resolution_x,S.render.resolution_y=int(1080*OL),int(1920*OL);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35
S.render.image_settings.file_format='PNG'
def kur(t):
    kam(kam_t(t));iz={}
    for ad,(ob,p) in YR.items():
        u=oran(ad,t);ob.data.bevel_factor_end=max(.0001,u);ob.hide_render=u<.003 or ad not in GOSTER
    bpy.context.view_layer.update()
    V=lambda q:[round(x,5) for x in wc(S,co,Vector(q))[:2]]
    for ad,(ob,p) in YR.items():iz[ad]=V(p[int(oran(ad,t)*499)])
    for n,(la_,lo_) in YER.items():iz[n]=V((*dun(lo_,la_),yuk(lo_,la_)+.008))
    iz['deniz']=V((*dun(38.0,23.15),0));iz['deniz2']=V((*dun(38.4,22.55),0))
    return iz
if __name__=='__main__':
    C_=os.environ.get('CIKTI','cikti');os.makedirs(C_+'/b',exist_ok=True)
    K_=[int(float(x)*KARE) for x in sys.argv[sys.argv.index('-t')+1].split(',')] if '-t' in sys.argv else range(*map(int,sys.argv[sys.argv.index('-a')+1].split(':'))) if '-a' in sys.argv else range(round(SURE*KARE))
    json.dump([kur(i/KARE) for i in range(round(SURE*KARE))],open(C_+'/iz.json','w'))
    for i in K_:
        y=f'{C_}/b/{i:04d}.png'
        if os.path.exists(y) and '-t' not in sys.argv:continue
        kur(i/KARE);S.render.filepath=y;bpy.ops.render.render(write_still=True)
