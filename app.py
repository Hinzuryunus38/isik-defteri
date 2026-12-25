import sqlite3
from pathlib import Path

from flask import Flask, g, jsonify, render_template, request


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "site.db"

app = Flask(__name__)


@app.get("/")
def index():
    count = get_db().execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
    return render_template("index.html", icerik_sayisi=count)


@app.get("/icerikler")
def icerikler_sayfasi():
    return render_template("icerikler.html")


@app.get("/ekle")
def ekle_sayfasi():
    return render_template("ekle.html")


@app.get("/hakkinda")
def hakkinda_sayfasi():
    return render_template("hakkinda.html")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_error=None):
    database = g.pop("db", None)
    if database is not None:
        database.close()


@app.get("/api/icerikler")
def list_icerikler():
    rows = get_db().execute(
        """
        SELECT id, baslik, aciklama, bilgi, olusturma
        FROM icerik
        ORDER BY id
        """
    ).fetchall()
    return jsonify([dict(row) for row in rows])


@app.post("/api/icerikler")
def create_icerik():
    if not request.is_json:
        return jsonify({"hata": "Geçerli bir JSON gövdesi gönderilmelidir."}), 400

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"hata": "Geçerli bir JSON nesnesi gönderilmelidir."}), 400

    baslik = payload.get("baslik")
    aciklama = payload.get("aciklama")
    if not isinstance(baslik, str) or not baslik.strip():
        return jsonify({"hata": "Başlık boş olamaz."}), 400
    if not isinstance(aciklama, str) or not aciklama.strip():
        return jsonify({"hata": "Açıklama boş olamaz."}), 400

    bilgi = payload.get("bilgi", "Fotoğrafçılık")
    if bilgi is not None and not isinstance(bilgi, str):
        return jsonify({"hata": "Kategori metin olmalıdır."}), 400
    if isinstance(bilgi, str):
        bilgi = bilgi.strip() or "Fotoğrafçılık"

    database = get_db()
    cursor = database.execute(
        "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
        (baslik.strip(), aciklama.strip(), bilgi),
    )
    database.commit()

    created = database.execute(
        """
        SELECT id, baslik, aciklama, bilgi, olusturma
        FROM icerik
        WHERE id = ?
        """,
        (cursor.lastrowid,),
    ).fetchone()
    return jsonify(dict(created)), 201


if __name__ == "__main__":
    app.run()
