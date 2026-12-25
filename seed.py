import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "site.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

SEED_CONTENTS = [
    (
        "Diyaframla Alan Derinliğini Yönetmek",
        "Diyafram, objektife giren ışık miktarını ve fotoğraftaki net alanın derinliğini etkiler. "
        "Düşük f değerleri arka planı yumuşatırken, yüksek f değerleri sahnenin daha geniş bir "
        "bölümünü net tutmaya yardımcı olur.",
        "Fotoğrafçılık",
    ),
    (
        "Enstantane ve Hareket",
        "Enstantane, sensörün ışığa ne kadar süre açık kalacağını belirler. Hızlı enstantane "
        "hareketi dondurabilir; daha uzun pozlama ise hareketi bulanık ve akışkan gösterebilir. "
        "Elde çekimde makinenin titremesini de hesaba katın.",
        "Fotoğrafçılık",
    ),
    (
        "ISO ile Işığa Duyarlılık",
        "ISO değerini yükseltmek loş ortamlarda daha aydınlık kareler elde etmeyi kolaylaştırır. "
        "Bunun karşılığında görüntüde gren oluşabilir. Mümkün olduğunda en düşük uygun ISO "
        "değeriyle başlayıp diğer pozlama ayarlarını da değerlendirin.",
        "Fotoğrafçılık",
    ),
    (
        "Kompozisyonda Sadeleşmek",
        "Kadrajda tek bir ana konu seçmek ve çevresindeki dikkat dağıtıcı unsurları azaltmak "
        "fotoğrafı daha anlaşılır kılar. Üçler kuralı iyi bir başlangıçtır; çizgiler, tekrarlar "
        "ve boş alanlarla da izleyicinin bakışını yönlendirebilirsiniz.",
        "Fotoğrafçılık",
    ),
    (
        "Altın Saatte Yumuşak Işık",
        "Gün doğumundan hemen sonra ve gün batımından önce ışık daha alçak açıdan gelir. Bu "
        "yumuşak, sıcak ışık portre ve manzara çekimlerinde hoş sonuçlar verebilir. Çekim "
        "saatini planlarken hava ve konumun ışığı değiştireceğini unutmayın.",
        "Fotoğrafçılık",
    ),
    (
        "Doğal Görünümlü Portreler",
        "Portre çekerken kişiyle rahat iletişim kurun ve arka planı sade tutun. Pencere ışığı "
        "gibi yumuşak bir ışık kaynağıyla başlayabilir, netliği gözlere alabilir ve kişiyi "
        "arka plandan biraz uzaklaştırarak daha belirgin kılabilirsiniz.",
        "Fotoğrafçılık",
    ),
]


def main():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        for baslik, aciklama, bilgi in SEED_CONTENTS:
            connection.execute(
                """
                INSERT INTO icerik (baslik, aciklama, bilgi)
                SELECT ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM icerik WHERE baslik = ? AND bilgi = ?
                )
                """,
                (baslik, aciklama, bilgi, baslik, bilgi),
            )
        connection.commit()
    finally:
        connection.close()

    print(f"Örnek içerikler hazır: {DATABASE_PATH}")


if __name__ == "__main__":
    main()
