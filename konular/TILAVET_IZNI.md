# Tilavet kaydının izni

## Güncel seçim: Sa'd el-Gâmidî (Yasin, 30.12.2026 11:51)

- **Dayanak:** Quran Foundation geliştirici şartları md. 2.2 ve 3.1 ile SSS sayfası (30.12.2026'da okundu): vakfın içeriği sosyal medya videosunda, vakfın adı (video ya da açıklamada) ve okuyucunun adı yazılarak kullanılabilir; biten video süresiz yayında kalabilir. SSS sayfası EveryAyah'ı da kapsanan ses adresleri arasında sayıyor; şartlar sayfasının kendi listesinde EveryAyah yok.
  https://api-docs.quran.foundation/legal/developer-terms/ · https://api-docs.quran.foundation/docs/tutorials/faq/
- **Şartlar:** künye her açıklamada (`tilavet.KUNYE`); inen ses dosyası en çok 1 hafta tutulur, depoya konmaz (yeniden barındırma yasak).
- **Sınır:** vakıf üçüncü kişilerin hakkı için garanti vermiyor; Gâmidî'nin kendi izin yazısı bulunamadı. Bir video sessize alınır ya da engellenirse aynı bölüm Muaykılî ile yeniden üretilir (`ayar.json` → `muaykili`, `degistir.yml`).
- **Bakılan, kullanılmayan:** Muhammed el-Fakîh (Yemen): hakları Hope Media'da saklı.

## Yedek: Mâhir el-Muaykılî (kurum kaydı)

**Hak sahibi:** Medine Kral Fehd Mushaf Basım Kurumu (مجمع الملك فهد لطباعة المصحف الشريف).

**İzin (kurumun "التلاوات الصوتية" sayfası, "حقوق الاستخدام" bölümü, özeti):** Kurumun genel sorumlusu olan Suudi İslâmî İşler Bakanı'nın onayıyla, sayfadaki tilavetlerin dijital kopyaları genel kullanıma ücretsiz açılmıştır: bilgisayar uygulamaları, yayın kanalları, internet siteleri, devlet kurumları ve özel kuruluşların işleri; Suudi Arabistan içinde ve dışında.

- Kanıt sayfası (4 Kasım 2026 kaydı): https://web.archive.org/web/20261104064619/https://qurancomplex.gov.sa/quran-audios/
- Kurumun sitesi Kasım 2026'da yenilendi; yeni sitede sesli tilavetler "yakında" görünüyor. Yeni sayfa açılınca izin metni yeniden okunur; değişmişse burası güncellenir.

**İzinde yazmayanlar:** video ve reklam geliri adıyla geçmiyor (ne izin ne yasak); kaynak gösterme şartı yok. Biz yine de okuyucuyu ve kurumu açıklamada yazarız.

**Kapsam:** Huzeyfî, Mâhir el-Muaykılî, Muhammed Eyyûb, Hâlid el-Mühennâ, İbrâhim el-Ahdar (Hafs) ve öteki rivayetler.

**Dosyalar:** `kurum_tilavet.py` kurumun kendi paketinden (download.qurancomplex.gov.sa, âyet âyet) alır; sunucu kapalıysa aynı dosyanın Wayback kaydından.
Dikkat: EveryAyah'taki Muaykılî ve Huzeyfî kayıtları, kurumun Muaykılî kaydıyla dalga karşılaştırmasında örtüşmedi (0,06-0,15). "Aynı hâfız" diye EveryAyah dosyası bu izne sayılmaz.

**Okuma kuralı:** âyet bütün okunur, kesilmez, altına ses konmaz.

**Seçim (Yasin, 29.12.2026 22:57):** Mâhir el-Muaykılî (`muaykili`); beğenmezse değişir. Kurumun paketleri tarandı: âyet âyet Hafs yalnız Muaykılî, Mühennâ ve Ahdar'da var. Huzeyfî (Kâlûn), Cüheynî (Dûrî) ve Sûsî paketleri başka rivayettir, Türkiye'deki mushafla (Hafs) örtüşmez; kullanılmaz. Huzeyfî'nin Hafs kaydı ile Eyyûb'un paketi bulunamadı.
