"""Blender karelerinin üstüne yer ve yol etiketlerini bindirir: python3 bindir.py <çıktı klasörü> [kare…]"""
import sys,json,subprocess,os,glob
from kagit import *
C_=sys.argv[1];IZ=json.load(open(C_+'/iz.json'))
def yer_var(x,yz,boy,sag):
    w=F(boy).getlength(yz)+36;s=x+30+w if sag else x+w/2;return float(np.clip((G-10-s)/50+1,0,1))
def ust(i):
    t=i/KARE;b=cv2.cvtColor(cv2.imread(f'{C_}/b/{i:04d}.png'),cv2.COLOR_BGR2RGB)
    if b.shape[1]!=G:b=cv2.resize(b,(G,Y),interpolation=cv2.INTER_LANCZOS4)
    b=b.astype('f4');yy=np.arange(Y)[:,None,None]/Y
    s=np.clip(1-yy/.24,0,1)**1.6*.8;b=b*(1-s)+np.array((232,214,188),'f4')*s          # uzaklık pusu
    b*=1-.25*np.clip(yy-.72,0,1)
    p=lambda n:(IZ[i][n][0]*G,(1-IZ[i][n][1])*Y)
    a,c=p('deniz'),p('deniz2');aci=-np.degrees(np.arctan2(c[1]-a[1],c[0]-a[0]))
    im=Image.new('L',(G,Y),0);ty=Image.new('L',(520,90),0);ImageDraw.Draw(ty).text((260,45),"Kızıldeniz",font=F(54,500,True),fill=255,anchor='mm');ty=ty.rotate(aci,expand=True,resample=3)
    im.paste(ty,(int((a[0]+c[0])/2-ty.width/2-90),int((a[1]+c[1])/2-ty.height/2+40)));q=(np.asarray(im,'f4')/255*.7*yum((t-ET+.1)/.8))[...,None];b=b*(1-q)+np.array((214,236,236),'f4')*q
    for k_,n in enumerate(YER):
        al_=yum((t-ET-k_*.15)/.4);x,y=p(n)
        if al_<=0 or not(20<x<G-20 and 20<y<Y-20):continue
        al_*=yer_var(x,n,44,n!='Mekke')
        if al_<=0:continue
        v=1+.35*max(0,np.sin((t-NAB)*6)) if n=="Bedir" and t>NAB else 1
        b=disk(b,x,y,15*v,(250,243,226),al_);b=disk(b,x,y,8*v,(70,50,36),al_,1)
        b=ciz_etiket(b,etiket(None,(x,y),n,44) if n!="Mekke" else etiket(None,(x,y+112),n,44,ust=True),al_)
    for ad in [a for a in("ordu","muslim","kervan") if a in GOSTER]:
        z0=YOL[ad]['z'][0][0];g=yum((t-z0+.2)/.35)
        if ad=="kervan":g*=1-yum((t-KAY)/.5)
        x,y=p(ad)
        if g<=.02 or not(-10<x<G+10 and 30<y<Y+10):continue
        if ad=='ordu':g*=yer_var(x,YOL[ad]['ad'],38,True)
        if g<=.02:continue
        b=disk(b,x,y,17,YOL[ad]['renk'],g);b=disk(b,x,y,6,(250,243,226),g,1);z=(255,248,236)
        e=etiket(None,(x,y),YOL[ad]['ad'],38,z,YOL[ad]['renk'],-1 if ad=="kervan" else 1,ust=ad=="muslim")
        b=ciz_etiket(b,e,g)
    return np.clip(b,0,255).astype('u1')
if len(sys.argv)>2:
    for i in map(int,sys.argv[2:]):Image.fromarray(ust(i)).save(f'{C_}/u_{i:04d}.png')
else:
    f=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {G}x{Y} -r {KARE} -i - -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p {C_}/arazi.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(round(SURE*KARE)):f.stdin.write(ust(i).tobytes())
    f.stdin.close();f.wait();print('TAMAM')
