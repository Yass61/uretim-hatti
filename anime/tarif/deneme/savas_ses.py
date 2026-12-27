import json,subprocess,numpy as np
SR=48000; D='/home/claude/uretim-hatti/anime/efekt/k/'; Z={a:t for a,t,_ in json.load(open('/tmp/sv/zaman.json'))}; N=int(24.09*SR); M=np.zeros((N,2),np.float32)
def oku(ad,hiz=1.0,af=''):
    f=f'asetrate={int(48000*hiz)},aresample={SR}'+(','+af if af else ''); b=subprocess.run(['ffmpeg','-v','error','-i',D+ad+'.ogg','-af','aresample=48000,'+f,'-f','f32le','-ac','2','-'],capture_output=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).copy()
def koy(ad,t,g=1.0,hiz=1.0,af='',sure=None,gir=0,cik=.05,pan=0):
    a=oku(ad,hiz,af)
    if sure:
        n=int(sure*SR); a=np.concatenate([a]*(n//len(a)+1))[:n]
    n=len(a); e=np.ones(n,np.float32)
    if gir: k=min(n,int(gir*SR)); e[:k]*=np.linspace(0,1,k)
    k=min(n,int(cik*SR)); e[-k:]*=np.linspace(1,0,k); a=a*e[:,None]*g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=int(t*SR); a=a[:N-i]; M[i:i+len(a)]+=a
# sessizlik ve yürüyüş
koy('ruzgar_acik',0,1.1,sure=Z['toynak']-.75,gir=.8,cik=.25)
for i in range(6): koy('adim_agir',Z['yuruyus']+.25+i*.5,.55,sure=.42,cik=.1,pan=(-.2,.15,0)[i%3])
koy('gok',Z['yuruyus']+.6,.16,sure=3.6,gir=1.5,cik=.6)
koy('kilic_cek',Z['kabza']+.05,.6)
koy('nefes',Z['toynak']-1.42,.75)                      # içe çekiliş; tam vuruşta kesilir
# hücum
h=Z['toynak']+.08; koy('gum_genis',h-.45,.0); koy('gume',h,1.0); koy('gum',h-.15,.8); koy('patlama',h,.6)
son=Z['carpisma']
for hz,g,p,o in ((1.25,.55,-.3,0),(1.42,.42,.35,.09),(1.1,.5,0,.16)): koy('trot',h+o,g,hz,sure=son-h-o,cik=.04,pan=p)
koy('gumbur',h,.55,sure=son-h,cik=.04); koy('sert_ruzgar',h,.30,sure=son-h,cik=.04); koy('kisneme',Z['hucum1']+.35,.38)
for a,p in (('kosu',.3),('kosu2',-.3)): koy('savur',Z[a]-.1,.75,pan=p)
koy('gume',Z['toynak2']+.02,.85); koy('hava',son+.02-2.45,.6)
# çarpışma: vuruştan önce 2 kare sessizlik
i=int((son-.07)*SR); M[i:int((son+.02)*SR)]*=.05
koy('kilic1',son+.03,1.0); koy('gume',son+.03,1.0); koy('patlama',son+.03,.7)
a,b,c=Z['dovus1'],Z['carpisma2'],Z['dovus2']; koy('buyuk_ates',a,.22,sure=Z['sonra']-a,cik=.1); koy('gumbur',a,.35,sure=Z['sonra']-a,cik=.1)
koy('savur',a-.08,.8,pan=.3); koy('savur2',a+.35,.6,pan=-.3); koy('kalkan',a+.62,.7); koy('savur2',a+.95,.6,pan=.3); koy('kilic2',a+1.12,.45)
koy('kilic2',b,.95); koy('gum',b-.15,.9)
koy('savur',c+.15,.7,pan=-.3); koy('kilic1',c+.5,.5,1.12); koy('savur2',c+.85,.7); koy('kilic1',c+1.12,1.0,.92); koy('gume',c+1.12,1.0); koy('patlama',c+1.12,.9)
# sonrası: yalnız rüzgâr
koy('ruzgar_acik',Z['sonra']+.05,1.0,sure=4.0,gir=1.4,cik=1.0)
M=np.tanh(M*1.9); M/=max(1e-6,np.abs(M).max())/.93
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-i','/tmp/sv/sessiz.mp4','-map','1:v','-map','0:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','/tmp/sv/bedir-savas-denemesi.mp4'],input=M.astype(np.float32).tobytes(),check=True)
r=np.sqrt((M**2).mean(1)); print([round(float(20*np.log10(r[int(k*SR/2):int((k+1)*SR/2)].mean()+1e-6))) for k in range(48)])
