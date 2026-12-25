# AI Kullanım Notları

## Prompt 1: İlk proje planı
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Projenin dosyalarını, sayfa akışını ve kabul ölçütlerini planlamak.
- Promptun tam metni:
```text
BPR201 final projesi için "Işık Defteri" adlı, fotoğrafçılığa yeni başlayanlara yönelik dinamik bir web sitesi yapacağım. Teknolojiler: HTML, CSS, JavaScript, Python Flask, SQLite. Login ve dış servis yok.
Sayfalar: Ana Sayfa, İçerikler, Ekle, Hakkında.
Dosya yapısı: app.py, schema.sql, seed.py, data/, templates/ (base.html, index.html, icerikler.html, ekle.html, hakkinda.html), static/ (style.css, script.js), screenshots/, README.md, AI_NOTLARI.md, TEST_NOTLARI.md.
Henüz kod yazma. Önce her dosyanın görevini, sayfa akışını ve her özellik için kabul ölçütlerini maddeler halinde planla.
```
- Yanıtın özeti: Dosya görevleri, ziyaretçi sayfa akışı ve özellikler için kabul ölçütlerini içeren bir proje planı sunuldu.
- Karar: [kabul ettim]
- Gerekçe: [Plan, şartnamedeki sayfaları ve özellikleri karşıladığı için kabul ettim.]

## Prompt 2: Veritabanı ve API
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Belirtilen SQLite şeması, başlangıç verileri ve JSON API uçlarını oluşturmak.
- Promptun tam metni:
```text
Plana göre schema.sql, seed.py ve app.py dosyalarını yaz.
Tablo: icerik (id INTEGER PRIMARY KEY AUTOINCREMENT, baslik TEXT NOT NULL, aciklama TEXT NOT NULL, bilgi TEXT, olusturma TEXT DEFAULT CURRENT_TIMESTAMP). "bilgi" alanı fotoğrafçılık kategorisini tutsun.
seed.py, data/site.db dosyasını oluştursun ve en az 6 özgün Türkçe içerik eklesin (diyafram, enstantane, ISO, kompozisyon, altın saat, portre). Tekrar çalıştırılınca kayıtlar çoğalmasın.
API: GET /api/icerikler tüm kayıtları JSON döndürsün. POST /api/icerikler yeni kayıt eklesin; başlık veya açıklama boş ya da yalnızca boşluksa 400 ve Türkçe hata mesajı döndürsün. SQL sorgularında parametre kullan.
```
- Yanıtın özeti: Şema, tekrarlı kayıt oluşturmayan seed betiği ve doğrulamalı parametreli GET/POST API oluşturuldu; geçici veritabanı testleri ve `git diff --check` başarılı olarak bildirildi.
- Karar: [kabul ettim]
- Gerekçe: [Kayıtlar SQLite'a yazıldı ve boş başlık reddedildiği için kabul ettim.]

## Prompt 3: Sayfalar
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Ortak menü ve istenen içeriklerle dört site sayfasını oluşturmak.
- Promptun tam metni:
```text
templates klasöründeki sayfaları yaz. base.html ortak menüyü içersin: Ana Sayfa, İçerikler, Ekle, Hakkında.
Ana sayfa: site adı, hedef kitle, kısa tanıtım, veritabanındaki içerik sayısı ve İçerikler sayfasına bağlantı.
İçerikler: kartlar sayfa açılırken API'den bir kez çekilsin; başlık, açıklama ve kategori göstersin. Kullanıcı verisini innerHTML ile değil textContent ile ekle.
Ekle: label'lı başlık, açıklama ve kategori alanları; POST ile kaydetsin, başarı veya hata mesajını göstersin.
Hakkında: fotoğrafçılığı neden seçtiğimi ve sitenin ziyaretçiye nasıl yardım ettiğini anlatan taslak metin.
```
- Yanıtın özeti: Ortak menü, dört sayfa, Flask rotaları, içerik yükleme/form gönderimi JavaScript'i ve duyarlı stiller oluşturuldu; sayfa/form kontrollerinin geçtiği bildirildi.
- Karar: [kabul ettim]
- Gerekçe: [Menü ve sayfalar çalıştığı, yeni kart kalıcı olduğu için kabul ettim..]

## Prompt 4: Arama
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: İçerik başlıklarına tarayıcıda çalışan arama ve sonuç geri bildirimi eklemek.
- Promptun tam metni:
```text
İçerikler sayfasına script.js ile arama ekle:
- label'lı bir arama kutusu olsun, yazdıkça yalnızca kart başlıklarını filtrelesin.
- Büyük/küçük harfe duyarsız olsun, Türkçe İ/ı için toLocaleLowerCase('tr-TR') kullan; baştaki ve sondaki boşlukları yok say.
- Sonuç sayacı eşleşen kart sayısını göstersin.
- Eşleşme yoksa boş sonuç mesajı görünsün.
- Temizle düğmesi kutuyu boşaltıp tüm kartları göstersin.
- Filtreleme tarayıcıda yapılsın, her tuşta API'ye istek atılmasın.
```
- Yanıtın özeti: Etiketli arama kutusu ve Temizle düğmesi eklendi; başlıklar tarayıcıda Türkçe yerel ayarıyla filtrelendi ve sonuç sayacı/boş sonuç mesajı sağlandı. İlgili senaryoların doğrulandığı bildirildi.
- Karar: [kabul ettim]
- Gerekçe: [Arama, sayaç, boş sonuç mesajı ve Temizle testlerden geçtiği için kabul ettim..]

## Prompt 5: Tasarım ve mobil uyumluluk
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Koyu fotoğrafçılık temalı, mobil uyumlu ve klavyeyle erişilebilir tasarım oluşturmak.
- Promptun tam metni:
```text
static/style.css dosyasında tüm sayfalar için fotoğrafçılık temasına uygun, sade ve koyu renkli bir tasarım yap. 390 px genişlikte yatay taşma olmasın, kartlar tek sütuna düşsün, menü alt satıra geçebilsin. Tab ile gezinirken bağlantı, input ve düğmelerde belirgin odak çerçevesi görünsün. Metin kontrastı yeterli olsun.
```
- Yanıtın özeti: Koyu temalı CSS, mobil tek sütunlu kartlar, satır kaydıran menü ve klavye odak çerçeveleri eklendi; kontrast ve CSS kontrollerinin geçtiği bildirildi.
- Karar: [kabul ettim]
- Gerekçe: [390 px'de taşma olmadığı ve odak görünür olduğu için kabul ettim..]

## Prompt 6: Hata ayıklama ve test incelemesi (1)
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Belirtilen arama, gezinme, kalıcılık ve boş başlık senaryolarını inceleyip sorunları düzeltmek.
- Promptun tam metni:
```text
Projeyi şu testlere göre incele: başlık araması; büyük harf ve kenar boşluğu; eşleşmeyen arama; Temizle ve yalnızca boşluk yazma; menü bağlantıları; 390 px ve Tab ile gezinme; yeni kaydın yenilemeden sonra kalması; sunucu yeniden başlayınca verilerin korunması; boş başlığın reddedilmesi. Sorunlu kodu dosya adıyla göster, nedenini açıkla ve düzelt.
```
- Yanıtın özeti: İlgili dosyaların kontrol edilip testlerin çalıştırılacağı, bulunan sorunların düzeltileceği belirtildi.
- Karar: [kabul ettim]
- Gerekçe: [Arama, sayaç, boş sonuç mesajı ve Temizle testlerden geçtiği için kabul ettim.]

## Prompt 7: Hata ayıklama ve test incelemesi (2)
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Belirtilen arama, gezinme, kalıcılık ve boş başlık senaryolarını inceleyip sorunları düzeltmek.
- Promptun tam metni:
```text
Projeyi şu testlere göre incele: başlık araması; büyük harf ve kenar boşluğu; eşleşmeyen arama; Temizle ve yalnızca boşluk yazma; menü bağlantıları; 390 px ve Tab ile gezinme; yeni kaydın yenilemeden sonra kalması; sunucu yeniden başlayınca verilerin korunması; boş başlığın reddedilmesi. Sorunlu kodu dosya adıyla göster, nedenini açıkla ve düzelt.
```
- Yanıtın özeti: İşlevsel senaryolarda sorun bulunmadığı ve kod değişikliği yapılmadığı bildirildi. Gerçek tarayıcı testi yapılamadığı için mobil görünüm ve klavye gezinmesi CSS üzerinden kontrol edildi.
- Karar: [kabul ettim]
- Gerekçe: [Kontrol sonuçları kendi testlerimle uyuştuğu için kabul ettim.]

## Prompt 8: README ve gitignore
- Tarih: 2026-12-25
- Araç: GitHub Copilot Chat (Agent modu)
- Amaç: Proje dokümantasyonunu ve istenen ignore kurallarını eklemek.
- Promptun tam metni:
```text
README.md yaz: proje amacı, hedef kitle, kurulum ve çalıştırma adımları (requirements.txt dahil), veritabanının seed.py ile üretildiği, tablo şeması, API uçları ve GitHub bağlantısı için bir yer. .env ve __pycache__ için .gitignore ekle.
```
- Yanıtın özeti: README proje açıklaması, kurulum, veritabanı, şema ve API belgeleriyle oluşturuldu; Flask bağımlılığı ve `.gitignore` kuralları eklendi ve doğrulandı.
- Karar: [kabul ettim]
- Gerekçe: [Kurulum adımlarını deneyip çalıştığını gördüğüm için kabul ettim.]

## Kod Açıklaması 1: Event listener
Dosya adı: `static/script.js`

```js
searchInput.addEventListener("input", () => filterContents(contentList));
```

Açıklama: [Bu kod, arama kutusuna (searchInput) bir olay dinleyicisi ekliyor. Kutuya her harf yazıldığında veya silindiğinde input olayı tetikleniyor ve filterContents fonksiyonu çalışıyor. Fonksiyona contentList veriliyor, böylece kartlar Enter'a basmadan, yazdıkça filtreleniyor.]

## Kod Açıklaması 2: Arama filtreleme koşulu
Dosya adı: `static/script.js`

```js
const matches = title.includes(query);
card.hidden = !matches;
```

Açıklama: [title.includes(query), kart başlığının arama kutusuna yazılan ifadeyi içerip içermediğini kontrol ediyor. Sonuç matches değişkeninde true veya false olarak tutuluyor. card.hidden = !matches satırı da eşleşmeyen kartları gizliyor, eşleşenleri gösteriyor. Kutu boşsa includes("") her zaman true döndüğü için tüm kartlar görünüyor.]
