# Işık Defteri

Işık Defteri, fotoğrafçılığa yeni başlayanların temel kavramları sade anlatımlarla
öğrenmesi ve kendi kısa notlarını eklemesi için hazırlanmış dinamik bir web projesidir.
Diyafram, enstantane, ISO, kompozisyon, ışık ve portre gibi konulara odaklanır.

## Hedef kitle

Fotoğraf makinesiyle yeni tanışan, temel ayarları öğrenmek ve çekim pratiğini
geliştirmek isteyen kullanıcılar hedeflenir. Siteye giriş gerekmez; içerikler ziyaretçilere
açıktır ve yeni içerik ekleme formu herkese açıktır.

## Teknolojiler

- Python ve Flask
- SQLite
- HTML, CSS ve JavaScript

## Kurulum ve çalıştırma

Python 3.9 veya üzeri gerekir. Proje kök dizininde sanal ortam oluşturup bağımlılıkları
kurun:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Ardından sanal ortam etkin durumdayken:

```bash
python -m pip install -r requirements.txt
python seed.py
python app.py
```

`seed.py`, `schema.sql` dosyasındaki tabloyu kullanarak `data/site.db` veritabanını
oluşturur ve örnek içerikleri ekler. Script tekrar çalıştırılabilir; mevcut örnek kayıtları
çoğaltmaz. Uygulama başlatıldıktan sonra <http://127.0.0.1:5000> adresini açın.

## Sayfalar

- `/` — Ana Sayfa: kısa tanıtım ve veritabanındaki içerik sayısı.
- `/icerikler` — İçerikler: içerik kartları ve başlıklarda çalışan yerel arama.
- `/ekle` — Ekle: yeni fotoğrafçılık notu gönderme formu.
- `/hakkinda` — Hakkında: projenin amacı ve taslak tanıtım metni.

## Veritabanı şeması

Veritabanı dosyası `data/site.db`, tablo adı `icerik`tir:

| Alan | Tür | Açıklama |
| --- | --- | --- |
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` | Otomatik artan kayıt kimliği |
| `baslik` | `TEXT NOT NULL` | İçerik başlığı |
| `aciklama` | `TEXT NOT NULL` | İçerik açıklaması |
| `bilgi` | `TEXT` | Fotoğrafçılık kategorisi |
| `olusturma` | `TEXT DEFAULT CURRENT_TIMESTAMP` | Oluşturulma zamanı |

## API

### `GET /api/icerikler`

Tüm içerikleri JSON dizisi olarak döndürür. Her kayıt `id`, `baslik`, `aciklama`, `bilgi`
ve `olusturma` alanlarını içerir.

### `POST /api/icerikler`

JSON gövdesiyle içerik ekler. `baslik` ve `aciklama` boş ya da yalnızca boşluk olamaz;
bu durumda Türkçe hata mesajıyla `400` döner. Başarılı ekleme `201` döndürür. `bilgi`
isteğe bağlıdır ve verilmezse `Fotoğrafçılık` olarak kaydedilir.

Örnek istek:

```json
{
  "baslik": "Işık yönünü gözlemlemek",
  "aciklama": "Konunun önünden ve yanından gelen ışığın etkisini karşılaştır.",
  "bilgi": "Fotoğrafçılık"
}
```

## GitHub

[Işık Defteri GitHub deposu](https://github.com/Hinzuryunus38/isik-rehberi)
