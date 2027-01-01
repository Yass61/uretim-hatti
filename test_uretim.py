"""Üretim hattının anahtar gerektirmeyen sınamaları.  Çalıştır: python3 test_uretim.py"""
import json
import os

import numpy as np
from PIL import features

import kurgu
import ses_provasi
import telegram
from hareket import Ayar, Hareket, HAREKETLER


def test_is_akislari_gecerli():
    import glob
    try: import yaml
    except ImportError: return
    for p in glob.glob('.github/workflows/*.yml'): assert yaml.safe_load(open(p, encoding='utf-8'))['jobs'], p


def test_onayli_ama_takvimsiz():
    import json, os, tempfile
    import paylas
    d = tempfile.mkdtemp(); k = d + "/bolumler/x"; os.makedirs(k)
    json.dump({"yayin_zamani": "2099-01-01T19:00:00+03:00"}, open(k + "/bolum.json", "w"))
    open(k + "/kararlar.jsonl", "w").write('{"karar": "onay"}\n')
    assert len(paylas.onayli_ama_takvimsiz(d)) == 1
    open(k + "/yayin.jsonl", "w").write('{"postproxy": "a"}\n')
    assert paylas.onayli_ama_takvimsiz(d) == []


def test_arapca_dizgi():
    # raqm yoksa Arapça harfler birleşmez; ayet kartı yanlış basılır
    assert features.check("raqm"), "Pillow raqm desteği yok: Arapça metin doğru dizilemez"


def test_gun_plani_ve_cikmayan():
    import soz_hazirla
    assert soz_hazirla.gun_plani("2026-12-31") == (["08:30", "13:00", "22:30"], ["soz"] * 3)
    assert soz_hazirla.gun_plani("2027-01-08") == (["08:30", "13:00", "19:00", "21:30"], ["soz", "soz", "soz", "ayet"])
    assert soz_hazirla.gun_plani("2027-01-08", ["13:00", "19:00"]) == (["08:30", "21:30"], ["soz", "ayet"])
    assert soz_hazirla.gun_plani("2027-01-02", ["13:00", "18:00"]) == (["08:30", "22:30"], ["soz", "soz"])
    assert soz_hazirla.gun_plani("2027-02-15") == (["08:30", "21:30"], ["soz", "ayet"])
    prog = json.load(open("sunucu/program.json"))
    assert len({i["ad"] for i in prog}) == len(prog) == 21


def test_parcala():
    p = kurgu.parcala("Ebû Talha, Medine'de hurmalığı en çok olan Ensârîydi.")
    assert " ".join(p) == "Ebû Talha, Medine'de hurmalığı en çok olan Ensârîydi."
    assert all(len(x.split()) <= 4 for x in p)


def test_cizelge_tahmin_ve_ses():
    bolum = {"cumleler": [{"id": "a", "metin": "Bir iki üç dört beş."}, {"id": "b", "bekle": 2.0}],
             "planlar": [{"gorsel": "x", "cumle": ["a"]}, {"kart": "ayet", "cumle": ["b"]}, {"kart": "son", "sure": 1.0}]}
    c, p, toplam = kurgu.cizelge(bolum)
    assert p[0]["bit"] == p[1]["bas"] and abs(toplam - p[-1]["bit"]) < 1e-6
    bolum["ses"] = {"zamanlar": {"a": [0.5, 3.0]}}
    c, p, _ = kurgu.cizelge(bolum)
    assert c[0]["bas"] == 0.5 and abs(c[0]["parcalar"][-1]["bit"] - 3.0) < 1e-6


def test_hareket_kareleri():
    r = np.random.default_rng(1)
    g = (r.random((192, 108, 3)) * 255).astype(np.uint8)
    d = np.linspace(0, 1, 192, dtype=np.float32)[:, None].repeat(108, axis=1)
    for ad in HAREKETLER:
        h = Hareket(g, d, Ayar(hareket=ad, hüzme=0.2))
        a, b = h.kare(0.0, 0.0), h.kare(1.0, 4.0)
        assert a.shape == g.shape and a.dtype == np.uint8
        assert np.abs(a.astype(int) - b.astype(int)).mean() > 0.5, ad + ": hareket yok"
    # aynı tohum aynı kareyi verir (yeniden üretilebilirlik)
    k1 = Hareket(g, d, Ayar()).kare(0.5, 2.0)
    k2 = Hareket(g, d, Ayar()).kare(0.5, 2.0)
    assert (k1 == k2).all()


def test_telegram_dugme_ve_cevap():
    d = json.loads(telegram.dugmeler("b12", telegram.ONAY))
    assert d["inline_keyboard"][0][0]["callback_data"] == "b12|onay"
    g = {"callback_query": {"data": "b12|red", "message": {"chat": {"id": 42}}}}
    assert telegram.cevap_coz(g, "42") == ("b12", "red", "")
    assert telegram.cevap_coz(g, "99") is None            # başka sohbetten gelen onay sayılmaz
    assert telegram.cevap_coz({"message": {"chat": {"id": 42}, "text": "sesi yavaşlat"}}, "42")[1] == "metin"


def test_kor_numaralama():
    a = [{"ses": str(i)} for i in range(10)]
    s1, s2 = ses_provasi.numarala(a, 5), ses_provasi.numarala(a, 5)
    assert s1 == s2 and [n for n, _ in s1] == list(range(1, 11))
    assert [x["ses"] for _, x in s1] != [x["ses"] for x in a]   # sıra karışmış olmalı


def test_ses_adaylari_dosyasi():
    ayar = json.load(open(os.path.join(os.path.dirname(__file__), "ses_adaylari.json"), encoding="utf-8"))
    assert all(x["motor"] in ses_provasi.MOTORLAR and x["ses"] for x in ayar["adaylar"])




def test_okunus():
    from okunus import okunus, sayi, sira
    assert sayi(1461) == "bin dört yüz altmış bir" and sayi(1000) == "bin" and sira(63) == "altmış üçüncü"
    assert okunus("II. Mehmed 1452–1481 arasında %75'ini aldı.", {}) == \
        "ikinci Mehmed bin dört yüz elli iki ile bin dört yüz seksen bir arasında yüzde yetmiş beşini aldı."
    assert okunus("Hz. Ömer b. Hattâb (r.a.) geldi.", {}) == "Hazreti Ömer bin Hattâb radıyallâhu anh geldi."
    assert okunus("Resûlullah (s.a.v.) buyurdu.", {}) == "Resûlullah sallallâhu aleyhi ve sellem buyurdu."
    assert okunus("Ebû Talha'nın bahçesi.", {}) == "Ebû Talha'nın bahçesi."        # sayısız metin değişmez
    assert okunus("Beyruhâ", {"Beyruhâ": "Bey-ru-hâ"}) == "Bey-ru-hâ"
    print("geçti: test_okunus")


def test_kapi():
    import tempfile
    from kapi import ButceAsildi, Kapi
    with tempfile.TemporaryDirectory() as d:
        k = Kapi(os.path.join(d, "defter.jsonl"), 0.10, os.path.join(d, "ob"))
        sayac = []
        uret = lambda: (sayac.append(1), b"veri")[1]
        y1 = k.cagir("gorsel", {"a": 1}, "img", 0.04, uret)
        y2 = k.cagir("gorsel", {"a": 1}, "img", 0.04, uret)           # ikinci kez ödenmez
        assert y1 == y2 and len(sayac) == 1 and k.harcanan() == 0.04
        assert k.tahmin([("gorsel", {"a": 1}, "img", 0.04), ("gorsel", {"a": 2}, "img", 0.04),
                         ("gorsel", {"a": 2}, "img", 0.04)]) == (0.04, 1, 1)
        k.cagir("gorsel", {"a": 2}, "img", 0.04, uret)
        try:
            k.cagir("gorsel", {"a": 3}, "img", 0.04, uret)            # bütçe 0,10: üçüncü çağrı durur
            raise AssertionError("bütçe aşılmalıydı")
        except ButceAsildi:
            pass
        try:
            Kapi(os.path.join(d, "d2.jsonl"), 1, os.path.join(d, "ob")).cagir(
                "ses", {"x": 1}, "mp3", 0.01, lambda: (_ for _ in ()).throw(OSError("ağ")), deneme=1)
            raise AssertionError("hata vermeliydi")
        except RuntimeError:
            pass
    print("geçti: test_kapi")


def test_bolum_denetimi():
    import copy
    import bolum as bd
    kok = os.path.dirname(os.path.abspath(__file__))
    klasor = os.path.join(kok, "bolumler", "ebu-talha")
    b = json.load(open(os.path.join(klasor, "bolum.json"), encoding="utf-8"))
    h, _ = bd.denetle(b, klasor)
    assert h == [], h
    k = copy.deepcopy(b)
    del k["cumleler"][1]["kaynak"]
    k["cumleler"][2]["metin"] = "Bursevî der ki bu böyledir."
    k["planlar"][3]["cumle"] = ["yok"]
    h, _ = bd.denetle(k, klasor)
    assert any("kaynak yok" in x for x in h) and any("Bursevî" in x for x in h) and any("bilinmeyen cümle" in x for x in h)
    print("geçti: test_bolum_denetimi")


def test_denetim_puani():
    import numpy as np
    import denetim
    tam = {"maddeler": [{"ad": ad, "gordugum": "hurma ağaçları ve kerpiç duvar görünüyor", "hukum": "geçti"}
                        for ad, _, _ in denetim.MADDELER]}
    assert denetim.puanla(tam) == (10, [])
    tam["maddeler"][0]["hukum"] = "kaldı"          # büyük hata: -3
    tam["maddeler"][4]["hukum"] = "kaldı"          # küçük hata: -1
    assert denetim.puanla(tam)[0] == 6
    tam["maddeler"][1]["gordugum"] = "yok"         # kanıtsız cevap sayılmaz
    assert denetim.puanla(tam)[0] is None
    sira = iter([{"maddeler": []}, {"maddeler": [{"ad": ad, "gordugum": "avlu, kuyu ve hurma gölgesi var", "hukum": "geçti"}
                                                  for ad, _, _ in denetim.MADDELER]}])
    kare = np.full((64, 36, 3), 120, np.uint8)
    assert denetim.goz(kare, "cümle", "m", sor=lambda *_: next(sira))[0] == 10      # geçersiz cevapta yeniden sorar
    assert denetim.kare_olc(np.zeros((8, 8, 3), np.uint8)) and not denetim.kare_olc(
        np.random.default_rng(1).integers(0, 255, (64, 64, 3)).astype(np.uint8))
    print("geçti: test_denetim_puani")


def test_ses_ve_gorsel_sahte_motorla():
    """Ücretli çağrılar sahte motorla: zamanlar ölçülür, ikinci çalıştırma önbellekten gelir."""
    import subprocess
    import tempfile
    import gorsel
    import ses
    from kapi import Kapi
    sayac = []

    def sahte(metin, aday):
        sayac.append(metin)
        with tempfile.NamedTemporaryFile(suffix=".mp3") as f:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                            f"sine=frequency=180:duration={0.2 + 0.05 * len(metin.split()):.2f}", f.name], check=True)
            return open(f.name, "rb").read()

    b = {"cumleler": [{"id": "a", "metin": "II. Mehmed geldi."}, {"id": "t", "bekle": 1.0}, {"id": "b", "metin": "Sonra gitti."}],
         "planlar": [{"istem": "palm grove", "cumle": ["a"]}, {"kart": "ayet", "cumle": ["t"]}, {"istem": "palm grove", "cumle": ["b"]}]}
    ayar = {"ses": {"motor": "sahte", "ses": "x"}, "gorsel": {"saglayici": "gemini", "aday": 2}, "fiyatlar": {"sahte": 1.0}}
    with tempfile.TemporaryDirectory() as d:
        k = Kapi(os.path.join(d, "defter.jsonl"), 5, os.path.join(d, "ob"))
        s = ses.uret(b, ayar, os.path.join(d, "ses"), k, motorlar={"sahte": (sahte, [])})
        z = s["zamanlar"]
        assert sayac[0] == "ikinci Mehmed geldi."                      # motora okunuş gider
        assert abs(z["a"][0] - ses.ACILIS_SN) < 0.01 and z["a"][1] < z["t"][0] < z["t"][1] < z["b"][0] < z["b"][1]
        assert abs((z["t"][1] - z["t"][0]) - 1.0) < 0.01
        assert abs(ses._sure(s["dosya"]) - (z["b"][1] + ses.ARA_SN + ses.KAPANIS_SN)) < 0.15
        ses.uret(b, ayar, os.path.join(d, "ses"), k, motorlar={"sahte": (sahte, [])})
        assert len(sayac) == 2                                         # ikinci tur önbellekten
        cagri = []
        r = gorsel.uret(b, ayar, k, cagri=lambda m, i, t: (cagri.append(t), b"img")[1])
        assert len(cagri) == 2 and r[0] == r[2] and len(r[0]) == 2     # aynı istem iki planda: bir kez üretilir
        assert "No human faces" in gorsel.tam_istem("x")
    print("geçti: test_ses_ve_gorsel_sahte_motorla")



def test_gorsel_saglayicilari_sahte_ag():
    """Sağlayıcı cevaplarının çözülmesi; ağ sahte (gerçek API'ler bu ortamdan erişilemez)."""
    import base64
    import sys
    import types
    import gorsel

    gonderilen = []

    class Cevap:
        def __init__(self, kod, veri):
            self.status_code, self._veri, self.text = kod, veri, json.dumps(veri)
            self.content = b"PNG"

        def json(self):
            return self._veri

        def raise_for_status(self):
            pass

    sira = []

    def post(url, **kw):
        gonderilen.append((url, kw.get("json")))
        return sira.pop(0)

    sahte = types.SimpleNamespace(post=post, get=lambda *a, **k: Cevap(200, {}))
    eski = sys.modules.get("requests")
    sys.modules["requests"] = sahte
    os.environ["GEMINI_GORSEL_API_KEY"], os.environ["RECRAFT_API_KEY"] = "g", "r"
    try:
        b64 = base64.b64encode(b"resim").decode()
        sira[:] = [Cevap(400, {"error": "Unknown field seed"}),
                   Cevap(200, {"candidates": [{"content": {"parts": [{"text": "x"}, {"inlineData": {"data": b64}}]}}]})]
        assert gorsel._gemini("gemini-nano-banana-2.1", "istem", 5) == b"resim"
        assert "seed" not in gonderilen[-1][1]["generationConfig"]                  # tohumsuz yeniden denedi
        assert gonderilen[-1][1]["generationConfig"]["imageConfig"]["aspectRatio"] == "9:16"
        sira[:] = [Cevap(200, {"candidates": [{"finishReason": "PROHIBITED_CONTENT"}]})]
        try:
            gorsel._gemini("m", "istem", 5)
            raise AssertionError("hata vermeliydi")
        except RuntimeError as h:
            assert "PROHIBITED_CONTENT" in str(h)
        sira[:] = [Cevap(400, {"error": "invalid size"}), Cevap(200, {"data": [{"b64_json": b64}]})]
        assert gorsel._recraft("recraftv4_1", "istem", 5) == b"resim"
        assert gonderilen[-1][1]["size"] == "2:3"                                  # 9:16 reddedilince dikey yedek
        ayar = {"gorsel": {"saglayici": "gemini", "aday": 1, "saglayicilar": {"recraft": {"usd": 0.04}}}}
        assert gorsel.ayar_coz(ayar) == ("gemini", "gemini-nano-banana-2.1", 0.0504)
        assert gorsel.ayar_coz(ayar, "recraft")[2] == 0.04
        assert set(gorsel.hazir_saglayicilar()) >= {"gemini", "recraft"}
    finally:
        del os.environ["GEMINI_GORSEL_API_KEY"], os.environ["RECRAFT_API_KEY"]
        if eski is not None:
            sys.modules["requests"] = eski
        else:
            del sys.modules["requests"]
    print("geçti: test_gorsel_saglayicilari_sahte_ag")



def test_toplu_gorsel():
    import base64
    import tempfile
    import gorsel
    from kapi import Kapi

    cevap = lambda b: {"response": {"candidates": [{"content": {"parts": [{"inlineData": {"data": base64.b64encode(b).decode()}}]}}]}}
    j = {"done": True, "response": {"inlinedResponses": {"inlinedResponses": [cevap(b"A"), cevap(b"B")]}}}
    assert len(gorsel._toplu_cevaplar(j)) == 2
    assert len(gorsel._toplu_cevaplar({"dest": {"inlinedResponses": [cevap(b"A")]}})) == 1
    assert gorsel._gorsel_baytlari(cevap(b"XY")["response"]) == b"XY"
    ayar = {"gorsel": {"saglayici": "gemini", "aday": 1, "toplu": True}}
    bolum = {"planlar": [{"istem": "bir"}, {"istem": "iki"}, {"kart": "ayet"}]}
    with tempfile.TemporaryDirectory() as k:
        kapi = Kapi(k + "/defter.jsonl", 5, k + "/on")
        tutar, yeni, _ = gorsel.tahmin(bolum, ayar, kapi)
        assert yeni == 2 and abs(tutar - 0.0504) < 1e-6          # iki görsel, yarı fiyat
        eski, gorsel._gemini_toplu = gorsel._gemini_toplu, lambda m, o, *a, **kw: [b"IMG1", None]
        eski_anahtar, gorsel.anahtar = gorsel.anahtar, lambda s: "x"
        eski_cagri = gorsel.CAGRILAR["gemini"]
        gorsel.CAGRILAR["gemini"] = lambda m, i, t: b"SYNC"           # toplu gelmeyen normal fiyatla üretilir
        try:
            gorsel.uret(bolum, ayar, kapi)
        finally:
            gorsel._gemini_toplu, gorsel.anahtar = eski, eski_anahtar
            gorsel.CAGRILAR["gemini"] = eski_cagri
        assert abs(kapi.harcanan() - (0.0252 + 0.0504)) < 1e-6, kapi.harcanan()
    print("geçti: test_toplu_gorsel")


def test_cift_onay_ve_bos_slot():
    import tempfile, onay, paylas
    from datetime import datetime
    from zoneinfo import ZoneInfo
    eski = os.getcwd()
    with tempfile.TemporaryDirectory() as k:
        os.chdir(k)
        try:
            os.makedirs("bolumler/x")
            json.dump({"baslik": "X"}, open("bolumler/x/bolum.json", "w"))
            yaz = lambda karar: open("bolumler/x/kararlar.jsonl", "a").write(json.dumps({"tur": "video", "karar": karar}) + "\n")
            yaz("bekliyor")
            ortam = {"ONAY_KIMLIK": "v:x", "ONAY_KARAR": "onay"}
            assert onay.coz(ortam)["asama"] == "yayinla"
            yaz("onay")
            assert onay.coz(ortam)["asama"] == "yayinla"          # onaylı ama yayına gidememiş: yeniden dener
            open("bolumler/x/yayin.jsonl", "w").write(json.dumps({"postproxy": "a", "zaman": "2026-12-01T19:00:00+03:00"}) + "\n")
            assert onay.coz(ortam)["asama"] == "yok"              # ikinci basış yok sayılır
            yaz("bekliyor")
            assert onay.coz(ortam)["asama"] == "yayinla"          # yeni video gelince yeniden onaylanabilir
        finally:
            os.chdir(eski)
    tz = ZoneInfo("Europe/Istanbul")
    with tempfile.TemporaryDirectory() as k:
        eski_kok, paylas.KOK = paylas.KOK, k
        try:
            os.makedirs(f"{k}/bolumler/a"); os.makedirs(f"{k}/bolumler/b")
            open(f"{k}/bolumler/a/yayin.jsonl", "w").write(
                json.dumps({"zaman": "2026-12-01T19:00:00+03:00"}) + "\n" +
                json.dumps({"zaman": "2026-12-03T19:00:00+03:00", "iptal": True}) + "\n")
            open(f"{k}/bolumler/b/yayin.jsonl", "w").write(json.dumps({"zaman": "2026-12-05T19:00:00+03:00"}) + "\n")
            s = paylas.sonraki_slot({"takvim": {"gunler": [1, 3, 5], "saat": "19:00"}}, datetime(2026, 11, 30, 4, 0, tzinfo=tz))
            assert s.startswith("2026-12-03T19:00"), s            # iptal edilen Perşembe boşluğu doldurulur
        finally:
            paylas.KOK = eski_kok


def test_dagitim():
    import dagit, paylas
    b = {"baslik": "Kapı · 1", "paylasim_metni": "metin", "etiketler": ["siyer"]}
    uzun = dict(dagit.alanlar("facebook", b, 125.0, "k.jpg", {}, "77"))
    kisa = dict(dagit.alanlar("facebook", b, 82.0, "k.jpg", {}, "77"))
    assert uzun["platforms[facebook][format]"] == "post" and kisa["platforms[facebook][format]"] == "reel"   # Reel 90 sn sınırı
    assert dict(dagit.alanlar("tiktok", b, 125.0, None, {}))["platforms[tiktok][disable_comment]"] == "false"
    y = dict(dagit.alanlar("youtube", {**b, "en": {"baslik": "T", "aciklama": "D"}}, 60, "tr.jpg", {}))
    assert y["platforms[youtube][contains_synthetic_media]"] == "true" and "platforms[youtube][cover_url]" not in y
    p = [{"id": "ig", "platform": "instagram", "profile_group_id": "z"}, {"id": "yt-baska", "platform": "youtube", "profile_group_id": "m"}]
    assert dagit.hesap_sec(p, "ig", "youtube") is None          # başka kanalın hesabı asla seçilmez
    assert dagit.hesap_sec(p + [{"id": "yt", "platform": "youtube", "profile_group_id": "z"}], "ig", "youtube") == "yt"
    assert paylas.ayni_an("2027-02-08T16:00:00.000Z", "2027-02-08T19:00:00+03:00") and not paylas.ayni_an(None, "2027-02-08T19:00:00+03:00")
    assert paylas.temiz_etiket("ihlâs/gizli amel") == "ihlâs" and paylas.temiz_etiket("i̇srâ") == "isrâ"
    m = paylas.aciklama({"tur": "soz", "baslik": "x", "soyleyen": "Fudayl", "soz": "Söz.", "tefekkur": "t", "kaynak": "K", "yayin_zamani": "2030-01-01"})
    assert m.startswith("Fudayl\n\n“Söz.”") and "Kaynak: K" in m


def test_hikaye():
    import hikaye
    from datetime import datetime, timezone
    s = datetime(2027, 1, 1, 9, tzinfo=timezone.utc)
    g = lambda b, e, p, k=0, z="2026-12-30T19:30:00.000Z", **x: {"bolum": b, "platform": "instagram", "platform_durum": "published", "zaman": z, "ham": {"reach": e, "shares": p, "saved": k}, **x}
    G = {"1": g("cok-izlenen", 40000, 100), "2": g("cok-gonderilen", 5000, 200), "3": g("az", 400, 90), "4": g("eski", 9000, 900, z="2026-12-20T19:30:00.000Z"),
         "5": g("fb", 9000, 900, platform="facebook"), "6": g("kondu", 9000, 900), "7": g(None, 9000, 900)}
    assert hikaye.adaylar(G, {"kondu"}, s) == ["cok-gonderilen", "cok-izlenen", "az"]


def test_bekleyenler():
    import tempfile, bekleyen
    with tempfile.TemporaryDirectory() as k:
        for ad, kararlar in (("a", ["bekliyor"]), ("b", ["bekliyor", "onay"]), ("c", ["bekliyor", "not"]), ("d", ["red"])):
            os.makedirs(f"{k}/{ad}")
            json.dump({"baslik": "Başlık " + ad}, open(f"{k}/{ad}/bolum.json", "w"))
            with open(f"{k}/{ad}/kararlar.jsonl", "w") as f:
                for x in kararlar:
                    f.write(json.dumps({"tur": "video", "karar": x}) + "\n")
        assert [a for a, _ in bekleyen.bekleyenler(k)] == ["a", "c"]
        open(os.path.join(k, "a", "yayin.jsonl"), "w").write('{"zaman": "2026-12-01T19:00:00+03:00"}\n')
        assert [a for a, _ in bekleyen.bekleyenler(k)] == ["c"]      # takvime giren artık beklemez
    assert "yok" in bekleyen.metin([]) and "(2)" in bekleyen.metin([("a", "A"), ("c", "C")])


def test_tarz():
    import glob, sys
    sys.path.insert(0, "anime"); import bant, types   # bant: var olan kare yeniden çizilmez, eksik olan bulunur
    _m = types.SimpleNamespace(P=[dict(ad="a", y="x1.jpg", s=1), dict(ad="b", y="k1", s=1), dict(ad="c", y="k2", s=1)], KLIP={"k1": ("x2.jpg", "", 4), "k2": ("x1.jpg", "", 4)}, SES_LISTE="furkan-3-masal")
    _p = bant.plan(_m, {bant.R + "x1.jpg", bant.V + "k2.mp4"}); assert _p == dict(kare=["x2"], klip=["k1"], ses=True), _p
    from unittest import mock; import ses_provasi, struct, base64 as _b, tempfile as _t, subprocess as _s, numpy as _n   # WAV gelirse kuyruktaki bilgi ses sanılmaz
    _q = (_n.sin(_n.arange(24000) / 20) * 3000).astype("<i2").tobytes(); _k = b"\xff\x7f" * 2000
    _w = b"RIFF" + struct.pack("<I", 36 + len(_q) + 8 + len(_k)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, 24000, 48000, 2, 16) + b"data" + struct.pack("<I", len(_q)) + _q + b"junk" + struct.pack("<I", len(_k)) + _k
    _r = mock.Mock(status_code=200); _r.json.return_value = {"candidates": [{"content": {"parts": [{"inlineData": {"data": _b.b64encode(_w).decode()}}]}}]}
    with mock.patch("requests.post", return_value=_r), mock.patch.dict(os.environ, {"GEMINI_API_KEY": "x"}), _t.NamedTemporaryFile(suffix=".mp3") as _f:
        _f.write(ses_provasi.gemini("a", {"ses": "x"})); _f.flush(); _a = _n.frombuffer(_s.run(["ffmpeg", "-v", "error", "-i", _f.name, "-f", "s16le", "-"], capture_output=True).stdout, "<i2"); assert abs(_a.astype(int)).max() < 6000, abs(_a.astype(int)).max()
    from ses_bol import hizala
    _h = hizala([["bin", "ordu"], ["kervan", "kurtuldu"]], [(w, i, i + .5) for i, w in enumerate("türkçe oku bin ordu kervan kurtuldu".split())]); assert _h[0][0] == 2 and _h[1][1] == 5.5, _h   # okunan üslup tarifi atılır
    sys.path.insert(0, "anime"); import tarz
    for f in glob.glob("anime/kapi-*-film.json"):
        assert tarz.denetle(json.load(open(f, encoding="utf-8")), True) == [], f   # onaylı bölümler kalıbın kendisidir
    def s(m): return [{"metin": m}]
    iyi = [{"sure": 5, "soz": s("Bir baba oğlunu gördü.")}, {"sure": 3, "baslik": "F"}] + [{"sure": 6, "soz": s("Karşıda duruyorlardı.")}] * 12 + [
        {"sure": 6, "soz": s("Kur'ân şöyle anlatır:")}, {"sure": 14, "ayet": [58, 22]}, {"sure": 6, "soz": s("Üç kişi öne çıktı.")}]
    assert tarz.denetle({"cekimler": iyi}) == []
    kotu = [dict(c) for c in iyi]; kotu[13], kotu[4] = {"sure": 6, "soz": s("Mekke'nin büyükleri.")}, kotu[-2]; kotu = kotu[:-2] + kotu[-1:]; del kotu[1]
    h = " ".join(tarz.denetle({"cekimler": kotu}))
    assert all(x in h for x in ("kartı", "ortasında", "hazırlayan", "yasak söz")), h


def test_durdur():
    """Durdur düğmesi: bekleyen gönderi silinir, çıkmış olana dokunulmaz; onaylı videoda red yok sayılmaz."""
    import tempfile, onay, paylas
    eski, asil, silinen = os.getcwd(), paylas.iptal, []
    paylas.iptal = lambda ad, pid, dosya="yayin.jsonl": silinen.append((pid, dosya))
    try:
        os.chdir(tempfile.mkdtemp()); os.makedirs("bolumler/x"); open("bolumler/x/bolum.json", "w").write("{}")
        open("bolumler/x/kararlar.jsonl", "w").write('{"tur": "video", "karar": "onay"}\n')
        open("bolumler/x/yayin.jsonl", "w").write('{"postproxy": "a", "zaman": "2099-01-01T08:30:00+03:00"}\n{"postproxy": "b", "zaman": "2020-01-01T08:30:00+03:00"}\n')
        assert not onay.coz({"ONAY_KIMLIK": "v:x", "ONAY_KARAR": "red"})["tekrar"] and onay.coz({"ONAY_KIMLIK": "v:x", "ONAY_KARAR": "onay"})["tekrar"]
        assert "Durduruldu" in onay.durdur("x") and silinen == [("a", "yayin.jsonl")]
    finally: os.chdir(eski); paylas.iptal = asil


def test_kurum_tilavet():
    """Serbest kurum kaydı: âyet dosyası adından bulunur (sure ile âyet karışmaz), depodaki kopya ağa çıkmadan kullanılır."""
    import io, tempfile, zipfile, kurum_tilavet, tilavet
    b = io.BytesIO(); z = zipfile.ZipFile(b, "w")
    for n in ("054/10-054045-A08.mp3", "054/10-054004-A08.mp3", "045/10-045054-A08.mp3"): z.writestr(n, "x")
    assert kurum_tilavet.bul(z, 54, 45) == "054/10-054045-A08.mp3" and kurum_tilavet.bul(z, 45, 54) == "045/10-045054-A08.mp3"
    kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ses", "tilavet", "muaykili"); y = os.path.join(kok, "999999.mp3"); os.makedirs(kok, exist_ok=True)
    open(y, "w").write("ses")
    try: h = tilavet.indir("muaykili", 999, 999, os.path.join(tempfile.mkdtemp(), "a.mp3")); assert open(h).read() == "ses"
    finally: os.remove(y)


def test_tilavet_kunyesi():
    """Seçili okuyucunun künyesi vardır ve tilavetli Kapı bölümlerinin açıklamasında yazar."""
    import glob, paylas, soz_hazirla
    k = soz_hazirla.tilavet_kunyesi(); assert k
    for f in glob.glob("anime/kapi-[0-9]*-film.json"):
        if '"tilavet": [' in open(f, encoding="utf-8").read():
            ad = os.path.basename(f)[:-10]; assert k in paylas.aciklama(json.load(open(f"bolumler/{ad}/bolum.json", encoding="utf-8"))), ad


def test_panel_durum():
    """Sunucu paneli: biçim doğru, kimlikler tek, geçersiz alan yok; gerçek kayıtlarla çalışır."""
    import sys
    from datetime import datetime
    sys.path.insert(0, "sunucu"); import panel_durum as p
    v = p.durum(os.path.dirname(os.path.abspath(__file__)), datetime(2026, 12, 30, 15, 0, tzinfo=p.TZ), []); json.dumps(v)
    assert v["surum"] == 1 and isinstance(v["zaman"], int) and v["kanal"][0]["renk"] == "zv"
    assert len({f["id"] for f in v["film"]}) == len(v["film"]) and all(f["asama"] in range(7) and 0 <= f["yuzde"] <= 100 for f in v["film"])
    assert all(u["duzey"] in ("sari", "kirmizi") for u in v.get("uyari", [])) and all(a["duzey"] in ("iyi", "bilgi", "sari", "kirmizi") for a in v["abonelik"])
    for t in v["takvim"]: datetime.strptime(t["bas"], "%Y-%m-%d")
    assert all(x["kanal"] == "zaviye" for k in ("bekleyen", "film", "takvim", "biten", "sayi") for x in v.get(k, []))


if __name__ == "__main__":
    for ad, f in sorted(globals().items()):
        if ad.startswith("test_"):
            f()
    print("hepsi geçti")
