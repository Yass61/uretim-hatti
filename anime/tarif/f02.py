"""Furkan 2 · Kura. Ana nesne: evin eşiği ve iki kura oku. Metin onaylı (konular/bedir-metinler.md)."""
AD = "FURKAN"; BOLUM = "2. Bölüm · Kura"; SIRADAKI = "3. Bölüm · Kervan"; KAYNAK = "Kaynak: İbn Sa’d, et-Tabakāt 3/367"
KUM = (128, 172, 208)
P = [dict(ad="acilis", y="hg01", e=4, s=4.3, kapat=.3), dict(ad="kart", s=3.0),
     dict(ad="iki", y="hk02b.jpg", s=5.8, z=(1.0, 1.16), cy=.42, x=(.5, .62), ac=.6, pus=(.10, .05, KUM)),
     dict(ad="baba", y="hg03", e=5, s=5.4, ac=.3), dict(ad="aile", y="hk05.jpg", s=4.1, z=(1.12, 1.0), cy=.45, pus=(.10, .05, KUM), kapat=.25),
     dict(ad="el", y="hg06", e=4, s=3.6), dict(ad="golge", y="hk07b.jpg", s=4.7, z=(1.0, 1.12), cy=.42, pus=(.14, .08, KUM)),
     dict(ad="ogul", y="hg04", e=4, s=4.5), dict(ad="kura", y="hg08", e=4, s=4.6, z=(1.0, 1.08), cy=.4), dict(ad="cek", y="hg09", e=4, s=4.8),
     dict(ad="git", y="hg10", e=5, s=5.2, kapat=.3), dict(ad="kal", y="hg11", e=5, s=6.8, ac=.7, kapat=.4),
     dict(ad="ok", y="hk12c.jpg", s=3.9, z=(1.0, 1.10), cy=.42, ac=.4, pus=(.22, .3, KUM), firtina="kapat"),
     dict(ad="kervan", y="hk13b.jpg", s=5.7, z=(1.14, 1.0), cy=.36, x=(.62, .5), pus=(.26, .28, KUM), firtina="ac"),
     dict(ad="ordu", y="hg14", e=5, s=6.6, z=(1.0, 1.06), ac=.4, isik=.05, ton=(.62, (.98, .96, .90))), dict(ad="son", s=5.4)]
SOZ = [("c1", "acilis", ("acilis", .5), "Baba ile oğuldan biri|evde kalacaktı."), ("c2", "duz", ("iki", .8), "İkisi de|Allah Resûlü (s.a.v.) ile|yola çıkmak istiyordu."),
       ("c3", "sahabe", ("baba", .6), "Baba, Hayseme’ydi (r.a.).|“Birimiz kalmalı” dedi.|“Bırak ben gideyim,|sen ailenin yanında kal.”"), ("c4", "duz", ("el", .6), "Oğlu (r.a.) kabul etmedi."),
       ("c5", "sahabe", ("golge", .5), "“Cennetten başka|bir şey olsaydı,|onu sana bırakırdım.”"), ("c6", "sahabe", ("ogul", .9), "“Ben bu yolda|şehit olmayı umuyorum.”"),
       ("c7", "acilis", ("kura", .5), "Kura çektiler."), ("c8", "acilis", ("cek", 2.2), "Oğlunun adı çıktı."), ("c9", "duz", ("git", .9), "Oğul yola koyuldu."), ("c10", "acilis", ("kal", 1.4), "Babası evde kaldı."),
       ("c11", "merak", ("kervan", 1.2), "Yola çıkanlar|bir kervanın peşindeydi."), ("c12", "acilis", ("ordu", 1.0), "Karşılarına çıkan,|kervan olmayacaktı.")]
EFEKT = [("acilis", .02, "bendir_kuru", -9), ("acilis", 1.3, "adim_cakil", -16, "lowpass=f=3000"), ("acilis", 2.1, "gumbur", -10, 2.2), ("iki", .2, "kumas", -24), ("baba", 3.2, "gicirti", -27, "lowpass=f=1500"), ("aile", .1, "ates", -22, "atrim=0:4"),
         ("el", .5, "deri", -13), ("ogul", .1, "kumas", -17), ("kura", .15, "bendir_kuru", -10), ("kura", 1.05, "tahta", -13, 930, 1), ("kura", 1.35, "tahta", -11, 1010, 2), ("kura", 2.25, "tahta", -12, 900, 3), ("kura", 2.5, "tahta", -10, 1040, 4),
         ("cek", 1.15, "tahta", -13, 780, 5), ("cek", 1.6, "bendir_kuru", -7), ("git", .5, "adim_cakil", -19, "lowpass=f=2500"), ("git", 1.5, "adim_cakil", -22, "lowpass=f=2000"), ("git", 2.5, "adim_cakil", -25, "lowpass=f=1600"), ("git", 4.2, "savur2", -13, "lowpass=f=1300"),
         ("kal", .3, "bendir_kuru", -12), ("kervan", -1.5, "kum", -10), ("ordu", .1, "bendir_kuru", -8), ("ordu", 2.4, "gumbur", -6, 4.2, "lowpass=f=600"), ("ordu", 4.9, "bendir_kuru", -7), ("ordu", 5.7, "bendir_kuru", -5)]
ORTAM = [("sicak", -23, [("acilis", 0, .7), ("acilis", 3.9, .7), ("kart", 0, 0), ("iki", 0, 0), ("iki", .8, .7), ("golge", 0, .7), ("kura", 0, .35), ("cek", 1.5, .2), ("git", 0, .8), ("kal", 1, .5), ("ok", 1, .3), ("kervan", 0, 0), ("SON", 0, 0)]),
         ("ruzgar", -19, [("acilis", 0, .2), ("kart", .5, .6), ("iki", 1, .15), ("ogul", 0, .4), ("kura", 0, .1), ("git", 0, .25), ("ok", 0, .5), ("kervan", 0, 1), ("ordu", 0, .8), ("ordu", 6.4, .9), ("son", .05, 0), ("SON", 0, 0)])]
