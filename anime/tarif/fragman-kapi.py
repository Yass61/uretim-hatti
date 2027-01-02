# Kapı fragmanı (Yasin onayı 02.01.2027 «Tamam onaylıyorum»). Tahta: konular/FRAGMAN.md
IS='/tmp/fr-kapi';CIKTI='/tmp/fr-kapi/Kapi_Fragman.mp4';BOY=76;SERT=1;M=(1.0,.5,.5)
mon=[('w04k',1.0),('x03k',1.0),('w08k',1.5),('sv5k',1.0),('r11k',1.0),('x10k',1.0)]
CAK={'w04k'};PERDE={'BASLIK':40,'T1':90,'T2':130,'T3':120}
S=[('ktk1',.3,3.0,1,M,-11,[],None),
 ('ktk2#a',.05,.85,1,M,-24,[(.35,.8,'Bir kapıdan,','a')],None),
 ('ktk2#b',2.0,4.35,1,M,-24,[(-.2,.5,'Bir kapıdan,','a'),(.55,2.2,'öldürmek için\nçıktı.','a')],None),
 ('ktk3',0,3.5,1,M,-21,[(.6,1.5,'Bir kapıdan,','a'),(1.7,3.2,'öfkeyle girdi.','a')],None),
 ('ktk4',.4,4.4,1,M,-23,[(.3,1.1,'Bir kapıyı,','a'),(1.4,3.5,'iman etmek için\nçaldı.','a')],None),
 ('ktk5#a',.2,3.3,1,M,-24,[(.35,1.2,'Bir kapıda,','a'),(1.5,3.0,'cennetle\nmüjdelendi.','a')],None)]
S+=[(k,a,a+.5,1,(1.06,.5,.5),None,[],None) for k,a in mon]
S+=[('ktk7#a',.1,2.4,1,M,-24,[(.85,2.1,'Bir gün sordu:','a')],None),
 ('ktk7#b',1.6,4.4,.68,(1.55,.5,.8),None,[(.2,1.95,'“O kapı\naçılacak mı,','a'),(2.25,3.3,'kırılacak mı?”','a')],None),
 ('ktk8',0,1.75,1,M,-16,[(.1,1.5,'Kırılacak.','a')],None),
 ('KARA',0,.9,1,M,None,[],None),
 ('ktk9',.1,4.4,.85,M,None,[(.2,1.95,'Adını herkes bilir.','a'),(2.3,4.4,'Hayatını\nmerak ediyor musun?','a')],None),
 ('ktk10',0,5.7,1,M,None,[(.05,5.7,'','L:BASLIK')],None),
 ('y09k',.5,1.8,1,M,None,[(-.2,1.5,'','L:T1')],None),
 ('r14k',.2,4.1,.96,M,None,[(-.2,4.3,'','L:T2')],None),
 ('ktk5#b',1.5,4.0,1,M,None,[(-.2,2.8,'','L:T3')],None),
 ('ktk12',0,4.0,1,M,None,[(1.25,3.5,'“Ömer izin istiyor.”','a')],None)]
U='\u2009'
KART={'KARA':[],'BASLIK':[(1290,U.join('KAPI'),210,'altin'),(1450,'Hz. Ömer’in (r.a.) hayatı',68,'krem')],
 'T1':[(860,'14',330,'altin'),(1080,U.join('BÖLÜM'),110,'krem')],
 'T2':[(720,'8 ŞUBAT',170,'altin'),(880,'her akşam 19.00',84,'krem'),(975,'pazar hariç',58,'krem'),(1070,'-',0,''),(1160,'Instagram · TikTok',62,'altin'),(1245,'Facebook',62,'altin')],
 'T3':[(820,'TAMAMI',150,'altin'),(980,'YouTube’da',110,'krem'),(1100,'@zaviyetr',62,'altin')]}
SES=[('a1','ktk2#a',0),('a2','ktk3',0),('a3','ktk4',0),('a4','ktk5#a',0),('a5','ktk7#a',0),('a6','ktk8',.05),('a7','ktk9',.05),('a8','ktk10',.1),('a9','y09k',0),('a10','ktk12',1.2)]
DAVUL=[('ktk2#a',0,-7),('ktk2#b',0,-11),('ktk3',0,-7)]+[(k,0,-6+i*.4) for i,(k,_) in enumerate(mon)]+[(k,.25,-13+i) for i,(k,_) in enumerate(mon)]
EFEKT=[('ktk1',.1,'bum',-9,2.2),('ktk1',1.75,'bum',-8,2.2),('ktk5#a',1.1,'yuksel',-13,2.0),('w04k',0,'yuksel',-11,3.0),('ktk7#a',0,'bum',-6,2.5),('ktk7#b',0,'kalp',-15,4.0),('ktk8',0,'bum',-3,1.7),('ktk10',.05,'bum',-5,2.5),('y09k',0,'bum',-9,1.5),('r14k',0,'bum',-9,1.5),('ktk5#b',0,'bum',-9,1.5)]
PARCA=[('ktk4',2.92,3.02,-14,'ktk12',.45),('ktk4',3.36,3.55,-14,'ktk12',.85)]
SUS=[('ktk4',0,.15),('KARA',0,.9)]
DIS={'ktk7#a':2,'ktk7#b':2,'ktk4':.15,'ktk12':.1}
