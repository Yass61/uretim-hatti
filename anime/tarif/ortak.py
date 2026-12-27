import json,re
toz=lambda g=.3,h=[10,-7]:{"tur":"toz","n":30,"guc":g,"hiz":h}
al=lambda g=.12:{"tur":"alev","guc":g}
N="anlatici"; A="Aşağıdaki cümleyi Türkçe, "; V="../../video/omer-video/"
def z(m,k=N,**a):
    m2=m.replace("|"," "); return {"kim":k,"metin":m2,**a,**({"bol":m.split("|")} if "|" in m else {})}
def kam(a,b,s=5,x=.5,y=.5,x2=None,y2=None): return [[0,a,x,y],[s,b,x if x2 is None else x2,y if y2 is None else y2]]
_AD=re.compile(r"([\w]+)((?:['’]\w+)?)\s*\((r\.a\.|r\.anhâ)\)")
def hurmet(C):
    """(r.a.) ve (r.anhâ) bölümde her isim için bir kez okunur; sonrakiler yalnız ekranda yazar (Yasin 27.12.2026). (s.a.v.) hep okunur."""
    G=set()
    for c in C:
        for s in c.get("soz",[]):
            kal=[]
            def f(m):
                kal.append(m.group(1) not in G); G.add(m.group(1)); return m.group(0) if kal[-1] else m.group(1)+m.group(2)
            y=_AD.sub(f,s["metin"])
            if y!=s["metin"]:
                s["oku"]=y; it=iter(kal)
                if s.get("bol"): s["obol"]=[_AD.sub(lambda m:m.group(0) if next(it) else m.group(1)+m.group(2),b) for b in s["bol"]]; assert " ".join(s["obol"])==y,(s["obol"],y)
def yaz(n,ad,C):
    import ses; ses.koy(n,C); hurmet(C); assert all(s["kim"]==N for c in C for s in c.get("soz",[]))
    S=dict(anlatici=dict(ses="Enceladus",ad="",tempo=1.2,stil=A+"sakin, tok, gerilim kuran bir hikâye anlatıcısı erkek sesiyle, doğal hızda oku:"))   # tek ses: herkesin sözünü anlatıcı aktarır (Yasin 27.12.2026)
    json.dump(dict(ad=ad,kareler="omer-kare",ugultu=True,ugultu_guc=.10,sesler=S,cekimler=C),open(f'/home/claude/uretim-hatti/anime/kapi-{n}-film.json','w'),ensure_ascii=False,indent=1)
