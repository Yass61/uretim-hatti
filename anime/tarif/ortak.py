import json
toz=lambda g=.3,h=[10,-7]:{"tur":"toz","n":30,"guc":g,"hiz":h}
al=lambda g=.12:{"tur":"alev","guc":g}
N="anlatici"; A="Aşağıdaki cümleyi Türkçe, "; V="../../video/omer-video/"
def z(m,k=N,**a):
    m2=m.replace("|"," "); return {"kim":k,"metin":m2,**a,**({"bol":m.split("|")} if "|" in m else {})}
def kam(a,b,s=5,x=.5,y=.5,x2=None,y2=None): return [[0,a,x,y],[s,b,x if x2 is None else x2,y if y2 is None else y2]]
def yaz(n,ad,C,sesler):
    S=dict(anlatici=dict(ses="Enceladus",ad="",tempo=1.2,stil=A+"sakin, tok, gerilim kuran bir hikâye anlatıcısı erkek sesiyle, doğal hızda oku:"),**sesler)   # Hz. Ömer (r.a.) seslendirilmez: sözünü anlatıcı aktarır (Yasin 27.12.2026)
    json.dump(dict(ad=ad,kareler="omer-kare",ugultu=True,sesler=S,cekimler=C),open(f'/home/claude/uretim-hatti/anime/kapi-{n}-film.json','w'),ensure_ascii=False,indent=1)
