"""Furkan 1: Hangi Topluluk? python anime/tarif/furkan1.py [plan]"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from furkan import kur
toz = lambda g=.3, h=[10, -7], n=30: {"tur": "toz", "n": n, "guc": g, "hiz": h}
S = ("sicak", -20); R = ("ruzgar", -21)
P = [
 dict(ad="kaya", video="fg01.mp4", vson=4, on=.5, soz=[("b1", "acilis", "Öğle sıcağında, göğsüne|kocaman bir kaya koydular.")], ortam=S, efekt=[(-.5, "adim_agir", .5, "atrim=0:0.5,volume=1,lowpass=f=500")]),
 dict(ad="kart", kare="fp02.jpg", baslik="FURKAN\n1. Bölüm · Hangi Topluluk?", ortam=S, kam=(1.0, 1.04, .5, .5), etki=[toz()]),
 dict(ad="vadi", kare="fp02.jpg", sonra=.4, soz=[("b2", "duz", "Mekke’de, kızgın kumun|üzerinde yatan Bilâl’di (r.a.).")], kam=(1.35, 1.6, .5, .62, .5, .64), etki=[toz()]),
 dict(ad="umeyye", video="fg03.mp4", vson=5, soz=[("b3", "dusman", "Başında Ümeyye bin Halef duruyordu:|“Ölünceye ya da|dininden dönünceye kadar|böyle kalacaksın.”")], efekt=[(.5, "kumas", .12)]),
 dict(ad="ehad", video="fg04.mp4", vson=4, on=.2, soz=[("b4", "sahabe", "Bilâl’in tek cevabı vardı:|“Ehad. Ehad.”|Allah birdir.")], ortam=("sicak", -26), sonra=.7),
 dict(ad="azdi", kare="fp05.jpg", on=.5, sonra=.9, soz=[("b5", "duz", "Müslümanlar azdı|ve güçsüzdü.")], ortam=R, kam=(1.12, 1.04, .5, .62, .5, .55), etki=[toz(.25)]),
 dict(ad="indi", kare="fp06.jpg", soz=[("b6", "duz", "O yıllarda Mekke’de|bir âyet indi:")], sonra=-.4, kam=(1.0, 1.025, .5, .5), etki=[toz(.12, [2, -3], 18)]),
 dict(ad="ayet", kare="fp06.jpg", tilavet=("t5445", 54, 45, "O topluluk bozulacak, arkalarını dönüp kaçacaklar. (Kamer, 45)"), kam=(1.025, 1.09, .5, .5, .5, .42), etki=[toz(.12, [2, -3], 18)]),
 dict(ad="soru", video="fg07.mp4", vson=4, on=.8, gec=1.5, soz=[("b7", "sahabe", "Rivayete göre|Hz. Ömer (r.a.) duydu,|kendi kendine sordu:|“Hangi topluluk?”")], ortam=("ruzgar", -22)),
 dict(ad="bos", video="fg08.mp4", vson=4, on=.2, sonra=.5, soz=[("b8", "duz", "Karşılarında bir ordu yoktu.|Kendilerinin de|ordusu yoktu.")], ortam=("ruzgar", -20)),
 dict(ad="hicret", video="fg09.mp4", vson=4.9, on=.4, sonra=.8, soz=[("b9", "duz", "Yıllar geçti.|Müslümanlar|Medine’ye göç etti.")], ortam=("ruzgar", -17), gec=1.0),
 dict(ad="cevapsiz", kare="r12.jpg", soz=[("b10", "duz", "Soru cevapsız kaldı.")], sonra=.9, ortam=("ruzgar", -23), gec=1.0, kam=(1.0, 1.06, .5, .5, .5, .4), etki=[toz(.12, [2, -3], 18)]),
 dict(ad="yol", kare="fp12.jpg", on=.3, soz=[("b11", "merak", "Bir gün Bedir yolu göründü.")], sonra=.3, ortam=("ruzgar", -20), kam=(1.55, 1.75, .5, .33, .5, .34), etki=[toz(.3)]),
 dict(ad="esik", video="fg10.mp4", vson=5, soz=[("b12", "merak", "Bir evde baba ile oğul,|o yol için kura çekecekti.")]),
]
if __name__ == "__main__": kur("Furkan · 1. Bölüm: Hangi Topluluk?", P, "/tmp/fd", "/tmp/fk", "/tmp/fk/furkan-1.mp4", "Kaynak: İbn Hişâm · Taberî", len(sys.argv) > 1)
