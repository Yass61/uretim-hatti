# Furkan fragmanı (Yasin onayı 02.01.2027). Tahta: konular/FRAGMAN.md
IS='/tmp/fr-furkan';CIKTI='/tmp/fr-furkan/Furkan_Fragman.mp4';BOY=76;SERT=1;M=(1.0,.5,.5)
SABIT={'ksd1b','kcehil1'}
mon=[('g17',1.0),('g18',1.0),('g10',1.0),('sv5k',1.0),('g31',.6)]
CAK={'ktf2','g17'};PERDE={'BASLIK':95,'T1':120,'T2':130}
S=[('ktf1',0,2.4,1,M,-26,[(.35,2.0,'Bedir’i\nbiliyor musun?','a')],None),
 ('ktf2',0,2.0,1,M,-12,[],None),
 ('ktf3',.2,2.3,1,M,-22,[(.15,1.9,'Bir yanda\nbin kişi.','a')],None),
 ('ktf4',.2,2.4,1,M,-24,[(.1,1.7,'Bir yanda\nüç yüz.','a')],None),
 ('ksd1b',.55,4.4,1,M,-18,[(.25,3.7,'“Vallahi,\nMekke’den çıkmam!”','k')],'Ümeyye bin Halef'),
 ('kcehil1',.45,5.05,1,M,-18,[(.1,2.3,'“Geride kaldığını\ngörürlerse,','k'),(2.75,4.55,'herkes geride kalır.”','k')],'Ebû Cehil'),
 ('ktf5',0,4.0,1,M,-23,[(.3,2.1,'Kaçmak için\naldığı deve,','a'),(2.4,3.75,'onu Bedir’e\ngetirdi.','a')],None),
 ('ktf6',.2,3.6,1,M,-25,[(.4,1.6,'Bir safta baba.','a'),(1.95,3.2,'Karşısında oğlu.','a')],None),
 ('ktf7',.1,3.9,1,M,-13,[],None)]
S+=[(k,a,a+.42,1,(1.06,.5,.5),None,[],None) for k,a in mon]
S+=[('KARA',0,.7,1,M,None,[],None),
 ('ktf8',.1,3.3,1,M,-26,[(.2,2.6,'Ve gökten\nyardım indi.','a')],None),
 ('g22',.2,4.9,.8,M,None,[(.5,2.7,'Kur’ân o güne\nbir ad verdi:','a'),(3.3,6,'','L:BASLIK')],None),
 ('ktf3#i',0,4.3,1,M,None,[(-.2,4.6,'','L:T1')],None),
 ('ktf4#i',0,4.4,.96,M,None,[(-.2,4.8,'','L:T2')],None),
 ('ktf9#a',0,2.35,1,M,-25,[(.05,1.5,'Gözcü döndü,','a'),(1.7,2.35,'dedi ki:','a')],None),
 ('ktf9#b',1.4,4.4,.62,(1.7,.12,.62),None,[(.55,2.1,'“Medine’nin\ndeveleri','a'),(2.2,3.7,'ölüm taşıyor.”','a')],None)]
U='\u2009'
KART={'KARA':[],'BASLIK':[(760,U.join('FURKAN'),170,'altin'),(920,'Bedir Savaşı',58,'krem'),(1010,'bölüm bölüm',58,'krem')],
 'T1':[(760,'24 ŞUBAT',170,'altin'),(930,'haftada',80,'krem'),(1060,'3 BÖLÜM',140,'altin')],
 'T2':[(730,'Instagram',92,'krem'),(850,'TikTok',92,'krem'),(970,'Facebook',92,'krem'),(1090,'YouTube',92,'krem'),(1190,'-',0,''),(1280,'@zaviye.tr',66,'altin')]}
SES=[('b1','ktf1',.45),('b2','ktf3',.05),('b3','ktf4',.05),('b4','ktf5',0),('b5','ktf6',0),('b6','ktf8',.15),('b7','g22',.25),('b8','ktf3#i',0),('b9','ktf9#a',-.7)]
DAVUL=[('ktf3',0,-7),('ktf3',.7,-10),('ktf3',1.4,-9),('ktf4',0,-7),('ktf5',0,-8),('ktf5',2.35,-8),('ktf6',0,-8),('ktf6',1.9,-8)]+[('ktf7',x,g) for x,g in((0,-9),(.8,-9),(1.5,-8),(2.1,-8),(2.6,-7),(3.0,-7),(3.35,-7))]+[(k,0,-6) for k,_ in mon]+[(k,.21,-11) for k,_ in mon]
EFEKT=[('ktf1',1.4,'yuksel',-14,1.0),('ktf2',0,'bum',-6,2.0),('ksd1b',0,'bum',-12,1.5),('kcehil1',0,'bum',-12,1.5),('ktf7',1.0,'yuksel',-11,4.9),('KARA',0,'bum',-3,.7),('g22',0,'kalp',-15,3.2),('g22',3.3,'bum',-3,2.5),('ktf3#i',0,'bum',-9,1.5),('ktf4#i',.05,'bum',-9,1.5),('ktf9#a',0,'kalp',-15,7.0)]
SUS=[('ktf8',-.35,.4)]
DIS={'ktf1':1.5,'ktf8':1,'ktf9#a':1.3,'ktf9#b':1.3,'ktf6':1,'ktf4':1}
