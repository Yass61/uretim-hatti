"""BEDİR savaş filmi (28.12.2026): iki saf → üçe üç → atlılar ve ok → bir avuç toprak, hücum → bire bir → sükût (Enfâl 17) → son. Metin: konular/bedir-savas-tasarim.md"""
import sys, json, os, subprocess; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'/home/claude/uretim-hatti/anime']; import canli
from bedir_deneme4 import v,s,el,T,siyah,tozlu,K
import gzip
def el(sure,z0,z1,x0=.5,y0=.5,x1=None,y1=None,titre=0,hz=0,t=1):   # tek, kesintisiz yumuşak kamera: elde kamera titremesi göz yoruyordu (Yasin 28.12.2026)
    return [[0,z0,x0,y0],[sure,z1,x0 if x1 is None else x1,y0 if y1 is None else y1]]
kum=[196,128,70]; B=lambda d,**k: dict(tur='renkten',sure=d,**k)
C=[
v('nal','fv4a',.2,1.4),
v('acilis','fv1',0,4,vurus=[B(.5,renk=siyah)]),
s('tuy','yk02',3.4,el(3.4,1.12,1.28,.55,.55,.6,.48),[T()]), s('tuy2','yk02',3.2,el(3.2,2.1,2.35,.66,.30,.68,.27,.0012,4),[T(30,.4),dict(tur='kumas',yer=[.68,.26],yari=[.22,.14],guc=.005,hiz=6)]),
s('bag','yk03',4.7,el(4.7,1.6,1.05,.52,.38,.5,.5),[T(),dict(tur='kumas',yer=[.82,.4],yari=[.24,.2],guc=.009,hiz=6)]),
s('sarik','yk04',4.2,el(4.2,1.7,1.12,.52,.52,.5,.5),[T(),dict(tur='kumas',yer=[.74,.55],yari=[.2,.07],guc=.009,hiz=6)]),
s('beyler','yk05',6.3,el(6.3,1.0,1.42,.5,.5,.5,.44),[T(60,.5),dict(tur='kumas',yer=[.5,.16],yari=[.6,.16],guc=.007,hiz=4)]),
s('ara','yk06',4.3,el(4.3,1.18,1.0,.5,.6,.5,.5),[T(40,.35)]),
v('uc3','yg07',0,4,6.8), v('kar3','yg08',0,4,7.2), s('kar4','yk08',1.2,el(1.2,1.7,1.85,.3,.42,titre=.002,hz=6),[T()]),
v('hamza','yg09',.5,1.92), v('hamza2','yg09',2.8,4,1.5,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[.2,1])]),
v('ali','yg10',.2,2.05), v('kilic','yg10',3.12,3.7,.7,kirp=[.56,.0,1,.44]), v('ali2','yg10',4.35,5,1.15,kirp=[0,.08,.8,.88]),
v('ubeyde','yg11',0,1.15,2.7),
s('tasima','yk12',7.6,el(7.6,1.55,1.0,.5,.62,.5,.5,.0012,1.5),[T(40,.3)]),
s('gok','yk25',3.3,el(3.3,1.0,1.06,.5,.45,.5,.38,.0006,1),[T(20,.2)],kirp=[0,0,1,.56]),
v('bekleyis','zg02',0,4,5.0), s('yaylar','zs03',4.4,el(4.4,1.02,1.32,.5,.5,.62,.33,.0016,3),[T()]), v('geliyor','zg04',0,1.5), s('uc','zs03',1.0,el(1.0,2.5,2.62,.80,.245,titre=.003,hz=14),[T(20,.3)]),
v('ustumuze','zg04',1.5,3.0), v('salvo','zg05k',0,3,3.3,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[0,1])]), v('kirildi','zg06',.6,4,3.9),
s('kum','yk06',3.4,el(3.4,1.5,1.7,.6,.85,.5,.86,.002,8),[T(120,.8,(60,-30))]), s('duvar','zs02',3.0,el(3.0,1.9,2.2,.72,.26,.72,.22,.002,6),[T(80,.6)]),
v('avuc','fv10',0,1.95,3.6), v('patla','fv10',3.56,4.0,.8,vurus=[B(.16,t=.62,renk=kum,ters=True)]),   # arada tek atlı beliriyor: Resûlullah'ın (s.a.v.) fiili anlatılırken karede tek kişi olmaz
v('hucum','yg15',0,4,4.5,vurus=[dict(tur='savrul',t=0,sure=.16,yon=[0,1])]), s('ayak','zs01',1.5,el(1.5,1.15,1.45,.45,.6,.5,.68,.012,10),[T(120,.8,(90,-60))]), v('kusbakisi','fv12',.4,3.3,3.0),
s('zubeyr','zs08',2.3,el(2.3,1.9,1.45,.42,.36,.46,.42,.0012,3),[T(60,.5)],vurus=[B(.5,renk=kum)]), v('zirhli','zg07',0,3,3.8), s('goz','zs07y',2.6,el(2.6,3.4,4.4,.5,.215,titre=.0012,hz=6),[T(20,.3)]),
v('dovus1','zg08',.8,2.72), v('dovus2','zg08',3.42,6.4,vurus=[dict(tur='savrul',t=0,sure=.2,yon=[-.2,1])]), v('hamle','zg08',6.9,8.45),
s('yarik','zs07y',.42,[[0,6.5,.5,.205],[.42,9.5,.5,.205]]), s('kara','zs10',.8,[[0,1.0,.5,.5],[1,1.0,.5,.5]],vurus=[dict(tur='renkten',t=-.01,sure=.001,renk=siyah,ters=True)]),
s('mizrak','zs10',4.8,el(4.8,1.45,1.12,.42,.38,.46,.44,.0008,1),[T(40,.35),dict(tur='kumas',yer=[.42,.44],yari=[.2,.07],guc=.007,hiz=4)],vurus=[B(1.0,renk=siyah)]),
v('kirik','yg17',0,1.15,2.1,vurus=[dict(tur='savrul',t=0,sure=.2,yon=[1,-.3])]), s('kabza','yk17y',2.6,el(2.6,2.5,2.8,.58,.31,titre=.0018,hz=5),[T(40,.5)]),
s('odun','yk18',7.4,el(7.4,1.6,1.0,.62,.45,.5,.5,.0012,2),[T(60,.45)]), v('donus','yg18',.25,4,5.0),
s('gencler','yk20',2.8,el(2.8,1.35,1.12,.5,.6,.5,.52,.0014,3),[T(60,.5)]), v('sahin','yg20',.7,5),
v('sukut','yg22',0,5.8,10.6,kirp=[.33,.22,1,.89]), v('hezimet','yg23',.1,6,11.6),
s('son','yk25',7.2,el(7.2,1.45,1.0,.5,.72,.5,.5,.0005,1),[T(25,.25),dict(tur='kumas',yer=[.66,.665],yari=[.1,.03],guc=.006,hiz=4)],vurus=[B(1.0,t=6.2,renk=siyah,ters=True)]),
]
for c in C:
    c['akici']=True
    for e in c.get('etki',[]):
        if e['tur']=='kumas': e['guc']*=.55; e['hiz']=e.get('hiz',3.2)*.7
def akit():   # yavaşlatılan klipler: tekrar eden kare takılma yapıyordu; ara kareler hareketten hesaplanır
    for c in C:
        if not c.get('video'): continue
        hz=(c['vson']-c['vbas'])/c['sure']
        if hz>=.97: continue
        y=f"ak_{c['ad']}.mp4"
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(c['vbas']),'-t',str(c['vson']-c['vbas']),'-i',K+c['video'],'-an','-vf',f"setpts=(PTS-STARTPTS)/{hz:.5f},minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,tpad=stop_mode=clone:stop_duration=1",'-t',str(c['sure']+.2),'-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',K+y],check=True)
        c.update(video=y,vbas=0,vson=c['sure'])
t=0; Z={}
for c in C: c['sure']=round(c['sure']*24)/24; c['_t']=t; Z[c['ad']]=t; t+=c['sure']
TOP=t
json.dump([[c['ad'],c['_t'],c['sure'],c.get('video'),c.get('vbas'),c.get('vson')] for c in C],open(K+'zaman6.json','w'))
ra=' (r.a.)'; sav=' (s.a.v.)'
SOZ=[   # ses, çekim, gecikme, ekran yazısı
('f1','acilis',.25,'Bedir. İki ordu karşı karşıya dizildi.'),('f2','tuy',.05,'Bu yanda, deve kuşu tüyüyle Hz. Hamza'+ra+'.'),('f3','bag',.05,'Kırmızı bağıyla Ebû Dücâne'+ra+'.'),('f4','sarik',.05,'Sarı sarığıyla Zübeyr bin Avvâm'+ra+'.'),
('f5','beyler',.15,'Karşıda Mekke’nin büyükleri: Utbe, Şeybe, Ebû Cehil.'),('f6','ara',.25,'Yabancı değillerdi. Aynı evlerde büyümüşlerdi.'),
('f7','uc3',.1,'Kureyş’ten üç kişi öne çıktı: Utbe, kardeşi Şeybe, oğlu Velîd.'),('f8','kar3',.15,'Karşılarına Hz. Hamza, Hz. Ali ve Ubeyde bin Hâris (r.anhüm) yürüdü.'),
('f9','hamza2',.35,'Şeybe düştü.'),('f10','ali2',.1,'Velîd düştü.'),('f11','ubeyde',.95,'Ubeyde ağır yaralandı. İki arkadaşı yetişti, onu omuzlayıp döndü.'),('f12','tasima',4.0,'“Yâ Resûlallah, ben şehit değil miyim?”'),('f13','gok',.55,'“Evet, şehitsin.”'),
('q1','bekleyis',.6,'Karşıda yüz at vardı. Bu yanda iki.'),('q2','yaylar',.25,'Emir açıktı: İyice yaklaştıklarında ok atın.'),
('f14','kum',.4,'Allah Resûlü'+sav+' yerden bir avuç çakıl aldı, Kureyş’e doğru attı: “Yüzler kararsın!”'),('f15','hucum',.0,'Sonra ashabına seslendi: “Hücum!”'),('f16','ayak',.15,'Dillerinde tek söz vardı: Ehad. Ehad.'),
('f17','zirhli',.1,'Zübeyr’in'+ra+' karşısındaki, baştan ayağa zırhlıydı. Yalnız gözleri görünüyordu.'),('q5','mizrak',.55,'Mızrağını geri aldığında, demiri eğrilmişti.'),
('f18','kirik',.28,'Ukkâşe bin Mihsan’ın'+ra+' kılıcı kırıldı.'),('f19','odun',.15,'Rivayete göre Allah Resûlü'+sav+' ona bir odun verdi.'),('f20','donus',.0,'Ukkâşe odunu salladı. Elinde kılıca döndü.'),
('f21','gencler',.1,'İki genç, Ebû Cehil’i arıyordu. Gördüler.'),('f22','sahin',1.55,'İki şahin gibi atıldılar.'),('f23','son',1.1,'Sayıları azdı. Yardım Allah’tandı.')]
BOL={'f14':['Allah Resûlü (s.a.v.)','yerden bir avuç çakıl aldı, Kureyş’e doğru attı:','“Yüzler kararsın!”'],'f19':['Rivayete göre Allah Resûlü (s.a.v.)','ona bir odun verdi.'],'f17':['Zübeyr’in (r.a.) karşısındaki, baştan ayağa zırhlıydı.','Yalnız gözleri görünüyordu.'],'f11':['Ubeyde ağır yaralandı.','İki arkadaşı yetişti, onu omuzlayıp döndü.']}   # saygı ifadesi addan ayrılmaz
def boy(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',K+f'w{n}.wav'],capture_output=True,text=True).stdout)
TIL=Z['sukut']+1.1
def film():
    P=[dict(ad='',metin=m,bas=round(Z[c]+q,3),bit=round(Z[c]+q+boy(n),3),**({'bol':BOL[n]} if n in BOL else {})) for n,c,q,m in SOZ]
    for a,b in zip(P,P[1:]):
        if a['bit']>b['bas']: print('ÇAKIŞMA',a['metin'][:40],round(a['bit']-b['bas'],2))
    ay=next(json.loads(l) for l in gzip.open('/home/claude/uretim-hatti/kuran/kuran.jsonl.gz','rt',encoding='utf-8') if '"sure": 8, "ayet": 17,' in l)
    return dict(cekimler=[dict(sure=c['sure']) for c in C],konusma=P,ust=[],
        ayet=dict(arapca=ay['arapca'],meal='Onları siz öldürmediniz, Allah öldürdü. Attığında da sen atmadın, Allah attı. Allah bunu, müminleri güzel bir imtihandan geçirmek için yaptı. Allah işitendir, bilendir. (Enfâl, 17)',bas=TIL-.1,bit=TIL+21.6,yer=230))
if __name__=='__main__':
    print('toplam',round(TOP,2)); json.dump(film(),open(K+'bedir-film.json','w'),ensure_ascii=False,indent=1)
    if len(sys.argv)<2: akit(); canli.ciz({'cekimler':C},'/tmp/sv',K+'sessiz6.mp4')
