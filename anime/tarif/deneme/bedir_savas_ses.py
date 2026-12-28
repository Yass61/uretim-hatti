"""BEDİR savaş filmi sesi: çekimlerin kendi sesi + earshot + zikir temposu + tek anlatıcı. Enfâl 17 okunurken altında hiçbir ses yok."""
import json,os,subprocess,sys,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bedir_savas import SOZ,TIL
SR=48000; K='/tmp/sv/'; D='/home/claude/uretim-hatti/anime/efekt/k/'; Zl=json.load(open(K+'zaman6.json')); Z={a[0]:a for a in Zl}; T=lambda a:Z[a][1]; TOP=Zl[-1][1]+Zl[-1][2]; N=int(TOP*SR)
B=lambda: np.zeros((N,2),np.float32)
def ff(a,af): open(K+'_g.raw','wb').write(a.astype(np.float32).tobytes()); return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i',K+'_g.raw','-af',af,'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
O={}
def oku(y,af='anull'):
    if (y,af) not in O: O[y,af]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',y,'-af',af+',aresample=48000','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    return O[y,af]
def koy(M,a,t,g=1,sure=None,gir=.0,cik=.04,pan=0):
    if sure: n=int(sure*SR); a=np.concatenate([a]*(n//len(a)+1))[:n]
    n=len(a); e=np.ones(n,np.float32); k=min(n,int(gir*SR)); e[:k]*=np.linspace(0,1,k); k=min(n,int(cik*SR)); e[n-k:]*=np.linspace(1,0,k)
    a=a*e[:,None]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=max(0,int(t*SR)); a=a[:max(0,N-i)]; M[i:i+len(a)]+=a
S=B(); ef=lambda ad,t,g=1,hiz=1.0,**k: koy(S,oku(D+ad+'.ogg',f'aresample=48000,asetrate={int(48000*hiz)}'),t,g,**k)
HED=dict(nal=-17,acilis=-34,uc3=-28,kar3=-29,hamza=-17,hamza2=-21,ali=-20,kilic=-22,ali2=-25,ubeyde=-23,bekleyis=-27,geliyor=-18,ustumuze=-13,salvo=-24,kirildi=-18,avuc=-20,hucum=-17,kusbakisi=-17,zirhli=-24,dovus1=-21,dovus2=-19,hamle=-16,kirik=-18,donus=-22,sahin=-17)
for ad,t,s,vid,vb,vs in Zl:
    if not vid or ad not in HED: continue
    a=oku(K+vid)
    if not len(a): print('sessiz',vid); continue
    a=a[int(vb*SR):int(vs*SR)]; r=20*np.log10(np.sqrt((a**2).mean())+1e-6); h=(vs-vb)/s
    if h<.97: a=ff(a,f'atempo={max(.5,h):.4f}')
    koy(S,a[:int((s+.05)*SR)],t,min(8,10**((HED[ad]-r)/20)),gir=.03,cik=.06)
t=T
# 0 iki saf
ef('patlama',0,.6); ef('trot',0,.7,1.25,sure=1.2,cik=.03); ef('gume',t('acilis')-.03,.9); ef('ruzgar_acik',t('acilis'),.6,sure=t('uc3')-1,gir=.2,cik=1.5)
ef('kumas',t('tuy')+1.6,.3); ef('gum',t('tuy2'),.5); ef('kumas',t('bag')+.2,.6); ef('deri',t('bag')+.9,.3,sure=1.2,cik=.4); ef('kumas',t('bag')+2.4,.45); ef('gum',t('bag'),.5); ef('kumas',t('sarik')+.8,.45); ef('gum',t('sarik'),.5)
ef('gum_genis',t('beyler'),.8); ef('gum',t('beyler')+3,.5); ef('kisneme',t('beyler')+1.2,.18); ef('kumas',t('beyler')+2,.3)
# 1 üçe üç
for i in range(9): ef('adim_agir',t('uc3')+.4+i*.76,.42,.9+.04*(i%3))
for i in range(11): ef('adim_cakil',t('kar3')+.3+i*.72,.28,.95+.04*(i%3))
ef('ruzgar_acik',t('uc3')-1,.4,sure=t('hamza')-t('uc3')+1,gir=1,cik=.4); ef('kilic_cek',t('kar4')+.45,.8)
h=t('hamza'); ef('savur',h+.62,.9,.75); ef('kalkan',h+.93,1.3,.85); ef('gume',h+.93,1.2); ef('kirilma',h+.96,.8); ef('gum_genis',t('hamza2'),.8); ef('patlama',t('hamza2')+.05,.35)
a=t('ali'); ef('adim_agir',a+.1,.5,1.2); ef('savur',a+.95,1.0); ef('adim_cakil',a+1.3,.5); ef('kilic1',t('kilic')-.05,1.1); ef('kilic2',t('kilic')+.02,.5); ef('savur',t('kilic')+.12,.5,1.3); ef('gume',t('ali2')-.02,.7); ef('gum',t('ali2'),.6)
u=t('ubeyde'); ef('kilic2',u,.6,.85); ef('gum',u+.05,.7); ef('nefes',u+.7,.5); [ef('adim_agir',u+.3+i*.33,.4,1.15) for i in range(5)]
ef('ruzgar_acik',u+1.5,.5,sure=t('bekleyis')-u-1,gir=1.5,cik=1.0); [ef('adim_cakil',t('tasima')+.4+i*1.05,.22,.85) for i in range(7)]
# 2 atlılar ve ok (deneme 4 düzeni)
b,y,g,uc,m,sv,kr=(t(x) for x in('bekleyis','yaylar','geliyor','uc','ustumuze','salvo','kirildi'))
ef('gumbur',b,.75,sure=sv-b,gir=6,cik=.02); ef('ruzgar_acik',b,.5,sure=y-b+2,gir=.5,cik=1.5)
for hz,gg,p,q in((1.18,.16,-.25,0),(1.36,.12,.3,.11)): ef('trot',b+1.2+q,gg,hz,sure=y-b-1.2,gir=2.5,cik=.3,pan=p)
for q,gg in((.4,.5),(2.4,.4)): ef('deri',y+q,gg,sure=1.6,cik=.4)
ef('gicirti',y+3,.35); ef('gicirti',uc+.1,.6)
for t0,s0 in((g,uc-g),(m,sv-m)):
    for hz,gg,p,q in((1.3,.75,-.2,0),(1.45,.6,.25,.09)): ef('trot',t0+q,gg,hz,sure=s0-q,cik=.03,pan=p)
ef('kisneme',m+.5,.35); S[int((sv-.02)*SR):int((sv+.10)*SR)]*=.0
for i,q in enumerate((.10,.13,.17,.22,.28)): ef('savur2',sv+q,.7,1.1-.05*i,pan=(-1)**i*.3)
ef('ok',sv+.12,1.0,sure=.7,cik=.4); ef('savur',sv+.15,.9); ef('hava',sv+.3,.9,sure=2.8,gir=.2,cik=.5); ef('ok',sv+.6,.4,.8,sure=1.8,cik=1)
for i in range(16): ef('ok',kr+.05+i*.11,.28+.1*(i%3),.9+.05*(i%5),sure=.35,cik=.2,pan=((i*7)%9-4)/9)
ef('gume',kr+.1,.8); ef('kisneme',kr+.9,.6); ef('kisneme',kr+1.5,.4,.9,pan=.4); ef('trot',kr+1.6,.4,1.2,sure=2.3,gir=.3,cik=1.2); ef('gum_genis',kr,.6)
# 3 avuç toprak, hücum
q0=t('kum'); av=t('avuc'); hu=t('hucum'); ef('ruzgar_acik',q0,.55,sure=hu-q0,gir=.6,cik=.05); ef('gumbur',q0+1,.6,sure=hu-q0-1,gir=6,cik=.03); ef('sert_ruzgar',av,.6,sure=hu-av,gir=2.5,cik=.03); ef('gume',t('patla')-.02,1.1); ef('patlama',hu-.12,.9)
for i in range(22): ef('adim_agir',hu+.1+i*.19,.30,1.05+.06*(i%4),pan=((i*5)%7-3)/7)
ef('trot',hu+.1,.45,1.3,sure=t('kusbakisi')-hu,cik=.2); ef('ruzgar_acik',hu,.4,sure=t('zubeyr')-hu,cik=.4)
kc=t('kusbakisi')+1.45; ef('gume',kc,1.3); ef('patlama',kc,1.1); ef('gum_genis',kc,.8); [ef(x,kc+.15+i*.17,.35,.9+.05*i,pan=((i*3)%5-2)/5) for i,x in enumerate(('kilic1','kalkan','kilic2','kilic1','kalkan','kilic2','kalkan'))]
# 4 Zübeyr (r.a.)
zi,go,d2,ha,ya,ka,mi=(t(x) for x in('zirhli','goz','dovus2','hamle','yarik','kara','mizrak')); ef('ruzgar_acik',t('zubeyr'),.5,sure=ka-t('zubeyr'),gir=.5,cik=.1); ef('kumas',t('zubeyr')+.4,.35)
for q in(.5,1.75,3.0): ef('adim_agir',zi+q,.9,.85); ef('kalkan',zi+q+.05,.10,1.3)
ef('nefes',go+1.0,.45); ef('gum',go,.55); k1=d2-.03; ef('savur',k1-.35,.7,.8); ef('kalkan',k1,1.2,.9); ef('gume',k1,1.0); ef('kilic2',k1+.02,.45,.8); ef('kirilma',k1+.05,.35)
ef('savur',d2+.35,.8,.8); ef('gume',d2+.72,.8); ef('kilic1',d2+.70,.35,.75); ef('adim_cakil',d2+1.5,.4); ef('nefes',d2+2.1,.5)
ef('adim_agir',ha+.55,.9); ef('savur2',ha+.8,1.0,.9); ef('gume',ha+1.0,.9); ef('hava',ha+.6,.8,sure=1.0,gir=.5,cik=.02); ef('gum',ya,.9)
S[int(ka*SR):int((ka+.75)*SR)]=0; ef('patlama',ka-.02,.55,.7,sure=.5,cik=.45); ef('kalkan',mi+.3,.25,.8); ef('ruzgar_acik',mi,.6,sure=t('kirik')-mi,gir=.8,cik=.05); ef('kumas',mi+1.8,.25)
# 4b Ukkâşe (r.a.)
ki,od,do=t('kirik'),t('odun'),t('donus'); ef('kilic1',ki,1.0,.9); ef('kirilma',ki+.02,1.2,1.2); ef('gume',ki,.9); ef('savur',ki+.2,.5,1.2); ef('gum',t('kabza'),.5); ef('nefes',t('kabza')+.5,.5)
ef('ruzgar_acik',ki+1,.45,sure=do-ki+3.5,gir=1,cik=1); ef('gicirti',od+4.6,.25); ef('savur',do+.35,.8,.9); ef('kirilma',do+.72,.6,1.3); ef('kilic_cek',do+1.35,1.1); ef('gum',do+1.4,.8)
# 4c iki genç
ge,sa=t('gencler'),t('sahin'); ef('ruzgar_acik',ge,.5,sure=sa-ge+1,cik=.8); ef('kisneme',ge+1.7,.25)
for i in range(16): ef('adim_agir',sa+1.0+i*.2,.36,1.2+.05*(i%3),pan=-.25 if i%2 else .25)
ef('trot',sa+1.6,.4,1.25,sure=2.6,gir=.6,cik=.05); ef('savur2',sa+2.2,.6); ef('kisneme',sa+3.4,.7); ef('hava',sa+3.0,.9,sure=t('sukut')-sa-3.0,gir=.8,cik=.01); ef('gumbur',sa,.6,sure=t('sukut')-sa,gir=3,cik=.01)
# 5 sükût: her şey kesilir
su=t('sukut'); S[int(su*SR):]=0; ef('ruzgar_acik',TIL+21.7,.5,sure=TOP-TIL-21.7,gir=1.6,cik=1.4)
# zikir temposu
M=B(); z1=oku(K+'z1.mp3','loudnorm=I=-16:TP=-2'); z2=oku(K+'z2.mp3','loudnorm=I=-16:TP=-2'); P=.5988
bir=z1[int(.51*SR):int((.51+32*P)*SR)]; iki=z2[int(6.12*SR):int((6.12+32*P)*SR)]
koy(M,bir,t('acilis')+1,.28,sure=t('uc3')-t('acilis')-1,gir=4,cik=.8)
koy(M,bir,t('uc3'),.34,sure=h-t('uc3')-.35,gir=1,cik=.05); hh=ff(bir,'atempo=1.12'); koy(M,hh,h+.95,.50,sure=u-h-.4,cik=.6)
koy(M,bir,b+.8,.40,sure=y-b-.8,gir=2.5,cik=.1); hb,hi=hh,ff(iki,'atempo=1.12'); koy(M,hb,y,.75,sure=sv-y,gir=.2,cik=.01); koy(M,hi,y+1,.55,sure=sv-y-1,gir=2.5,cik=.01); koy(M,hb,kr+.1,.55,sure=q0-kr+.6,cik=1.4)
koy(M,iki,q0+1,.40,sure=hu-q0-1.05,gir=5,cik=.02); h2,i2=ff(bir,'atempo=1.2'),ff(iki,'atempo=1.2'); L=t('zubeyr')-hu; koy(M,h2,hu,.85,sure=L+.5,cik=.6); koy(M,i2,hu,.7,sure=L+.5,cik=.6)
koy(M,bir,zi,.36,sure=t('dovus1')-zi,gir=1,cik=.05); koy(M,h2,t('dovus1'),.62,sure=d2+1.8-t('dovus1'),cik=.35); koy(M,i2,t('dovus1'),.4,sure=d2+1.8-t('dovus1'),gir=.6,cik=.35)
kal=oku(D+'gum.ogg'); [koy(M,kal,x,.5) for x in(d2+2.0,d2+2.6,ha+.1)]
koy(M,iki,t('kabza')+1,.26,sure=do+1.3-t('kabza')-1,gir=3,cik=.1); koy(M,h2,do+1.4,.55,sure=ge-do-1.4+.2,cik=.3); koy(M,bir,ge,.36,sure=sa+1.0-ge,gir=.3,cik=.05); f3=ff(bir,'atempo=1.32'); koy(M,f3,sa+1.0,.8,sure=su-sa-1.0,cik=.005); koy(M,ff(iki,'atempo=1.32'),sa+1.0,.65,sure=su-sa-1.0,gir=1,cik=.005)
koy(M,iki,t('son')+.6,.16,sure=TOP-t('son')-.6,gir=2.5,cik=1.6)
V=B()
for n,c,q,_ in SOZ: koy(V,oku(K+f'w{n}.wav'),t(c)+q)
gg=np.abs(V).max(1); gg=np.convolve((gg[::48]>.01).astype(np.float32),np.ones(260)/260,'same'); gg=np.clip(gg*3,0,1); duck=1-.5*np.interp(np.arange(N),np.arange(len(gg))*48,gg).astype(np.float32)
Y=np.tanh((S*.95+M)*duck[:,None]*1.15)*.80+V*1.12; Q=B(); koy(Q,oku(K+'t817.mp3','loudnorm=I=-15:TP=-2'),TIL,1.0)
assert np.abs(Y[int((TIL-.5)*SR):int((TIL+21.4)*SR)]).max()<1e-4, 'tilavetin altında ses var'
Y=np.clip(np.tanh((Y+Q)*1.05),-.95,.95)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','volume=1.2dB,alimiter=limit=0.80:level=false','-ar','48000',K+'ses6.wav'],input=Y.astype(np.float32).tobytes(),check=True)
for nm,A in(('efekt',S),('fon',M),('ses',V)): q=np.sqrt((A**2).mean(1)); print(nm,[round(float(20*np.log10(q[i*SR*4:(i+1)*SR*4].mean()+1e-6))) for i in range(int(TOP/4))])
