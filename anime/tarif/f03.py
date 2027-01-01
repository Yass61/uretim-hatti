"""Furkan 3 · Kervan (onaylı metin 31.12.2026). Ana nesne: hurma çekirdeği ve kumdaki izler. Plan: konular/denetim/furkan-3.md.
Ses: anime-kare dalı ses/furkan-3 (t87 = Enfâl 7, Gâmidî). y değeri .jpg ise kare kodla canlanır; klip gelince değişir."""
AD = "FURKAN"; BOLUM = "3. Bölüm · Kervan"; SIRADAKI = "4. Bölüm · En İyi Deve"; KAYNAK = "Kaynak: İbn Hişâm · İbn Sa’d · Buhârî 3951"; KUNYE = "Tilavet: Sa’d el-Gâmidî · Quran Foundation"
OTO = True; TEMPO = 1.0; SES_LISTE = "furkan-3-masal"; KARE_LISTE = "omer-kare"; CIKTI = "furkan-3-masal"; DENETIM = "konular/denetim/furkan-3.md"   # süreler sesten (ses_bol.py)
_K = "Anime film look kept exactly as in the picture. Slow, natural motion, steady camera. No face is shown. No new person, object or text appears. No blood. "
KLIP = {"kk02h": ("kk02b.jpg", _K + "Fine sand drifts over the camel resting marks, the crouching man seen from behind slowly moves his hand over the track, his cloak stirs in the wind.", 5),
        "kk04h": ("kk04.jpg", _K + "Wind slowly moves loose sand across the camel tracks toward the distant hills, low dust drifts, camera glides forward very slowly.", 4),
        "kk07h": ("kk07b.jpg", _K + "The man standing on the camel, seen from behind, raises his arms, his torn shirt flutters, the camel shifts its weight, smoke rises from the houses below.", 5),
        "kk09h": ("kk09.jpg", _K + "A hand takes the sheathed sword down from the wall, the belt swings, lamp light flickers.", 4),
        "kk10h": ("kk10.jpg", _K + "Two hands pull the saddle strap tight, leather stretches, the horse breathes and shifts.", 4),
        "kk15h": ("kk15.jpg", _K + "Far away, a few camels and small walking figures move slowly across the desert, dust trails behind them.", 5),
        "kk17h": ("kk17.jpg", _K + "Small waves wash over the empty shore and slowly erase the caravan tracks in the sand.", 5)}
KUM = (128, 172, 208); GECE = (120, 96, 70)
P = [dict(ad="acilis", y="kk01h", e=4.4, s=4, ek=.3, kapat=.2), dict(ad="kart", s=1.8),
     dict(ad="iz", y="kk02h", s=6.7, z=(1.0, 1.12), cy=.52, ac=.3, pus=(.14, .07, KUM)), dict(ad="adam", y="kk03h", e=4.4, s=4),
     dict(ad="develer", y="mg18", e=4.0, s=3.9), dict(ad="yakin", y="kk04h", s=4.2, z=(1.0, 1.14), cy=.40, pus=(.20, .12, KUM), kapat=.2),
     dict(ad="kiyi", y="harita-kiyi", e=5.0, s=5.0, enaz=5.0, ac=.2, toz=.06, isik=0), dict(ad="haberci", y="kk06h", e=4.4, s=4, ac=.4, kapat=.3),
     dict(ad="mekke", y="kk07h", s=5.6, z=(1.0, 1.10), cy=.40, ac=.3, pus=(.12, .06, (170, 160, 140))), dict(ad="cagri", y="kg08m", e=5, s=4.4),
     dict(ad="kilic", y="kk09h", s=3.3, z=(1.06, 1.16), cy=.42), dict(ad="kayis", y="kk10h", s=4.0, z=(1.0, 1.10), cy=.42), dict(ad="mizrak", y="kk11h", e=4.4, s=4),
     dict(ad="ordu", y="kk12h", e=4.4, s=4, z=(1.14, 1.14), cy=1.0, kapat=.2),
     dict(ad="kurtuldu", y="kk13h", e=4.4, s=4, ac=.4), dict(ad="cehil", y="kk14h", e=4.4, s=4),
     dict(ad="yolda", y="kk15h", s=6.6, z=(1.16, 1.0), cy=.40, ac=.4, pus=(.16, .08, KUM)),
     dict(ad="iki", y="harita-iki", e=7.2, s=7.2, enaz=7.2, on=1.1, toz=.06, isik=0), dict(ad="ayet", y="kk16.jpg", s=26.4, z=(1.24, 1.24), cy=(.62, .32), toz=.12),
     dict(ad="bos", y="kk17h", s=5.9, z=(1.0, 1.12), cy=.55, ac=.6, kapat=.3), dict(ad="ordugah", y="kk18h", e=4.4, s=4, ek=3.2, ac=.6), dict(ad="son", s=6.4)]
SOZ = [("v1", "acilis", ("acilis", .3), "Deve gübresini|avucunda ufaladı."), ("v2", "acilis", ("acilis", 3.9), "İçinden hurma|çekirdeği çıktı."),
       ("v3", "duz", ("iz", .6), "“Vallahi bu,|Yesrib’in yemi” dedi."), ("v4", "duz", ("iz", 4.0), "Yesrib, Medine’nin|eski adıydı."), ("v5", "duz", ("adam", .5), "Bu, Ebû Süfyân’dı.|O gün henüz|Müslüman değildi."),
       ("v6", "duz", ("develer", .3), "Kureyş’in kervanını|Şam’dan getiriyordu."), ("v7", "merak", ("yakin", .5), "Demek ki Müslümanlar|yakındaydı."), ("v8", "duz", ("kiyi", .6), "Kervanı yoldan çevirdi,|deniz kıyısından kaçırdı."),
       ("v9", "merak", ("haberci", .6), "Ama daha önce Mekke’ye|bir haberci göndermişti."), ("v10", "duz", ("mekke", .6), "Adam devesinin semerini|ters çevirdi,|gömleğini yırttı."), ("v11b", "duz", ("cagri", .5), "“Ey Kureyş!|Mallarınız gidiyor!|Yetişin, yetişin!”"),
       ("v12", "acilis", ("kilic", .3), "Mekke ayağa kalktı."), ("v13", "duz", ("kayis", .2), "Müşriklerin önde gelenleri|hemen silahlandı."), ("v14", "duz", ("mizrak", .4), "Gelemeyen, yerine|adam gönderdi."), ("v15", "duz", ("ordu", .5), "Bin kişilik ordu,|defler ve şarkıcılarla|yola çıktı."),
       ("v16", "duz", ("kurtuldu", .6), "Kervan kurtulunca|Ebû Süfyân orduya|haber gönderdi:"), ("v17", "duz", ("kurtuldu", 5.0), "“Malınız kurtuldu,|geri dönün.”"), ("v18", "duz", ("cehil", .6), "Ebû Cehil dönmedi:|“Bedir’e varmadan|dönmeyiz.”"),
       ("v19", "duz", ("yolda", .7), "Müslümanlar üç yüz|kişiden biraz fazlaydı."), ("v20", "acilis", ("yolda", 4.4), "İki atları vardı."), ("v21", "duz", ("iki", .5), "Onlar kervanı istiyordu."), ("v22", "acilis", ("iki", 3.2), "Allah ise başka|bir şey dilemişti:"),
       ("v23", "acilis", ("bos", .9), "Kervan gitmişti.|Geriye ordu kaldı."), ("v24", "acilis", ("ordugah", 1.6), "O orduda biri,|öldürüleceği haberini|almıştı.")]
TILAVET = ("ayet", 2.0, "t87", 8, 7, "Hani Allah size iki topluluktan birinin sizin olacağını vaat ediyordu. Siz güçsüz olanın sizin olmasını istiyordunuz. Allah ise sözleriyle hakkı ortaya koymak ve inkârcıların kökünü kesmek istiyordu. (Enfâl, 7)", 200)
EFEKT = [("acilis", .02, "bendir_kuru", -9), ("acilis", 1.0, "kagit", -24, "lowpass=f=1800"), ("iz", .2, "kumas", -22), ("adam", .1, "kumas", -20), ("develer", .4, "adim_cakil", -20, "lowpass=f=1100"), ("develer", 1.6, "adim_cakil", -21, "lowpass=f=1000"), ("yakin", .1, "bendir_kuru", -12),
         ("haberci", .1, "bendir_kuru", -10), ("haberci", .4, "trot", -19, "lowpass=f=1500"), ("mekke", .2, "deri", -20), ("cagri", .05, "savur2", -18, "lowpass=f=2500"), ("kilic", .1, "bendir_kuru", -7), ("kilic", 1.6, "kilic_cek", -17), ("kayis", .3, "deri", -13), ("mizrak", .2, "gicirti", -18, "lowpass=f=2500"),
         ("ordu", .1, "bendir", -9), ("ordu", 1.3, "bendir", -11), ("ordu", 2.5, "bendir", -10), ("ordu", 3.7, "bendir", -9), ("ordu", .2, "adim_agir", -17), ("ordu", 1.6, "adim_agir", -17), ("ordu", 3.0, "adim_agir", -17), ("cehil", .2, "at", -19), ("cehil", .3, "deri", -17),
         ("bos", .3, "bendir_kuru", -12), ("ordugah", .2, "bendir_kuru", -10), ("ordugah", 5.6, "gumbur", -8, 3.2, "lowpass=f=600"), ("ordugah", 8.2, "bendir_kuru", -5)]
ORTAM = [("ruzgar", -20, [("acilis", 0, .5), ("kart", .3, .4), ("iz", .3, .7), ("yakin", 1, 1), ("kiyi", .5, .3), ("haberci", .5, .9), ("mekke", .5, .5), ("ordu", 0, .4), ("kurtuldu", .5, .2), ("cehil", .3, .6), ("yolda", .5, .8), ("iki", 0, .7), ("iki", 6.6, .7), ("ayet", .9, 0), ("bos", 0, 0), ("bos", 1.2, .5), ("ordugah", .5, .3), ("son", .05, 0), ("SON", 0, 0)]),
         ("dalga", -21, [("acilis", 0, 0), ("kiyi", 0, 0), ("kiyi", .8, .9), ("haberci", 0, .5), ("haberci", .4, 0), ("kurtuldu", 0, 0), ("kurtuldu", .7, .9), ("cehil", 0, .7), ("cehil", .3, 0), ("bos", 0, 0), ("bos", 1.2, .9), ("ordugah", 0, .6), ("ordugah", .4, 0), ("SON", 0, 0)]),
         ("ates", -22, [("acilis", 0, 0), ("ordugah", 0, 0), ("ordugah", .8, 1), ("ordugah", 8.8, .8), ("son", .05, 0), ("SON", 0, 0)]),
         ("ugultu", -18, [("acilis", 0, .6), ("iz", 0, .4), ("yakin", 0, .8), ("kiyi", 1, .3), ("haberci", 0, 1), ("mekke", 0, .5), ("kilic", 0, .9), ("ordu", 0, 1), ("kurtuldu", .5, .2), ("cehil", 0, .9), ("iki", 0, .6), ("iki", 6.6, .6), ("ayet", .9, 0), ("bos", 0, 0), ("bos", 1.2, .4), ("ordugah", 1, .9), ("ordugah", 8.8, 1), ("son", 1, .4), ("SON", 0, 0)])]
