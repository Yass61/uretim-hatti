"""Furkan 2 · Kura (ikinci metin, 30.12.2026). Ana nesne: evin eşiği ve iki kura oku. Plan: konular/denetim/furkan-2.md.
Sesler: anime-kare dalı ses/furkan-2-son (d6 durakları kısaltıldı, d9 sonundaki talimat kesildi). mg20'nin yalnız ilk 0,95 sn'si kullanılır (sonrasında ok karışıyor)."""
AD = "FURKAN"; BOLUM = "2. Bölüm · Kura"; SIRADAKI = "3. Bölüm · Kervan"; KAYNAK = "Kaynak: İbn Sa’d, et-Tabakāt 3/367"
KUM = (128, 172, 208)
P = [dict(ad="acilis", y="hg01", e=4, s=4.0, kapat=.2), dict(ad="kart", s=1.8),
     dict(ad="develer", y="mg18", e=4.3, s=4.2, ac=.3), dict(ad="ev", y="hk15.jpg", s=5.6, z=(1.0, 1.10), cy=.48, x=(.5, .52), pus=(.12, .06, KUM)),
     dict(ad="cagri", y="hk16.jpg", s=5.9, z=(1.14, 1.0), cy=.45, pus=(.12, .06, KUM)), dict(ad="hafif", y="hk16.jpg", s=3.3, z=(1.75, 1.85), cy=.585, x=(.55, .57), pus=(.08, .05, KUM), kapat=.25),
     dict(ad="iki", y="hk02b.jpg", s=6.3, z=(1.0, 1.16), cy=.42, x=(.5, .62), ac=.5, pus=(.10, .05, KUM)),
     dict(ad="baba", y="hg03", e=5, s=6.2, ac=.3), dict(ad="aile", y="hk05.jpg", s=3.5, z=(1.10, 1.0), cy=.45, pus=(.10, .05, KUM), kapat=.2),
     dict(ad="el", y="hg06", e=4, s=2.9), dict(ad="golge", y="hk07b.jpg", s=5.2, z=(1.0, 1.12), cy=.42, pus=(.14, .08, KUM)),
     dict(ad="ogul", y="hg04", e=4, s=4.0), dict(ad="kura", y="mg20", e=.95, s=2.9, z=(1.25, 1.36), cy=.42, x=(.52, .54)), dict(ad="cek", y="mg21", e=4.3, s=4.8, z=(1.0, 1.05), cy=.45),
     dict(ad="git", y="hg10", e=5, s=5.0, kapat=.3), dict(ad="kal", y="hg11", e=5, s=6.8, ac=.7, firtina="kapat"),
     dict(ad="kervan", y="hk13b.jpg", s=5.2, z=(1.14, 1.0), cy=.36, x=(.62, .5), pus=(.26, .28, KUM), firtina="ac"),
     dict(ad="ordu", y="hg14", e=5, s=8.8, z=(1.0, 1.10), ac=.4, isik=.05, ton=(.62, (.98, .96, .90))), dict(ad="son", s=6.4)]
SOZ = [("c1", "acilis", ("acilis", .3), "Baba ile oğuldan biri|evde kalacaktı."), ("d1", "duz", ("develer", .7), "Kureyş’in büyük kervanı|Şam’dan dönüyordu."),
       ("d2", "duz", ("ev", .5), "Mekkeli müşrikler,|hicret edenleri yurtlarından|ve mallarından çıkarmıştı."), ("d3", "duz", ("cagri", .6), "Allah Resûlü (s.a.v.)|Müslümanları|o kervana çağırdı."), ("d4", "merak", ("hafif", .7), "Kimse savaş|beklemiyordu."),
       ("d5", "duz", ("iki", .6), "Hayseme (r.a.) ile|oğlu Sa’d (r.a.),|ikisi de gitmek istiyordu."), ("d6", "sahabe", ("baba", .5), "Babası|“Birimiz kalmalı” dedi.|“Bu defa beni|kendine tercih et.”"), ("d7", "sahabe", ("aile", .6), "“Ben gideyim,|sen ailenin yanında kal.”"),
       ("e8b", "duz", ("el", .6), "Oğlu kabul etmedi."), ("d9", "sahabe", ("golge", .5), "“Cennetten başka|bir şey olsaydı,|onu sana bırakırdım.”"), ("d10", "sahabe", ("ogul", .9), "“Ben bu yolda|şehit olmayı umuyorum.”"),
       ("c7", "acilis", ("kura", .5), "Kura çektiler."), ("e11b", "acilis", ("cek", 1.2), "Kura, oğluna çıktı."), ("e12b", "duz", ("git", .9), "Oğlu, yola çıkanlara|katıldı."), ("c10", "acilis", ("kal", 1.4), "Babası evde kaldı."),
       ("d13", "merak", ("kervan", 1.3), "Bir kervan için|çıkmışlardı."), ("d14", "acilis", ("ordu", 1.2), "Bedir’de karşılarında|bir ordu bulacaklardı.")]
EFEKT = [("acilis", .02, "bendir_kuru", -9), ("acilis", 1.3, "adim_cakil", -16, "lowpass=f=3000"), ("acilis", 2.1, "gumbur", -12, 1.9), ("develer", .5, "adim_cakil", -21, "lowpass=f=1100"), ("develer", 1.5, "adim_cakil", -22, "lowpass=f=1000"), ("develer", 2.6, "adim_cakil", -21, "lowpass=f=1100"), ("ev", .2, "gicirti", -25, "lowpass=f=1500"), ("hafif", .1, "bendir_kuru", -14),
         ("iki", .2, "kumas", -24), ("aile", .1, "ates", -22, "atrim=0:3.4"), ("el", .5, "deri", -13), ("ogul", .1, "kumas", -17), ("kura", .15, "bendir_kuru", -10), ("kura", 1.7, "tahta", -13, 930, 1), ("kura", 2.1, "tahta", -14, 1010, 2),
         ("cek", 0, "savur2", -20, "lowpass=f=2600"), ("cek", .1, "tahta", -10, 780, 5), ("cek", .9, "bendir_kuru", -7), ("git", .5, "adim_cakil", -19, "lowpass=f=2500"), ("git", 1.5, "adim_cakil", -22, "lowpass=f=2000"), ("git", 2.5, "adim_cakil", -25, "lowpass=f=1600"), ("git", 4.0, "savur2", -13, "lowpass=f=1300"),
         ("kal", .3, "bendir_kuru", -12), ("kervan", -1.5, "kum", -10), ("ordu", .1, "bendir_kuru", -8), ("ordu", 3.6, "gumbur", -6, 5.1, "lowpass=f=600"), ("ordu", 6.6, "bendir_kuru", -8), ("ordu", 7.5, "bendir_kuru", -6), ("ordu", 8.3, "bendir_kuru", -5)]
ORTAM = [("sicak", -23, [("acilis", 0, .7), ("acilis", 3.7, .7), ("kart", 0, .1), ("develer", 0, .1), ("ev", 0, .3), ("cagri", .8, .8), ("hafif", 3, .7), ("golge", 0, .7), ("kura", 0, .35), ("cek", 1.5, .2), ("git", 0, .8), ("kal", 1, .5), ("kervan", 0, 0), ("SON", 0, 0)]),
         ("ruzgar", -19, [("acilis", 0, .2), ("kart", .3, .5), ("develer", .3, .7), ("ev", 4, .5), ("cagri", 1, .15), ("ogul", 0, .4), ("kura", 0, .1), ("git", 0, .25), ("kal", 5, .4), ("kervan", 0, 1), ("ordu", 0, .8), ("ordu", 8.6, .9), ("son", .05, 0), ("SON", 0, 0)]),
         ("ugultu", -17, [("acilis", 0, .5), ("kart", 0, .7), ("develer", 0, .3), ("cagri", 0, .4), ("iki", 0, .5), ("golge", 0, .7), ("kura", 0, 1), ("cek", 4, .9), ("git", 1, .6), ("kal", 2, .9), ("kervan", 0, .5), ("ordu", 3, 1), ("ordu", 8.6, 1), ("son", 1, .5), ("SON", 0, 0)])]
