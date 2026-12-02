"""
app.py
RESTful API Inventaris Toko (Flask) dengan format JSON dan error handling.

Alur Client-Server:
  Client (browser / Postman / curl) --HTTP request--> Flask (routing) -->
  Inventaris (logika bisnis) --> JSON response + HTTP status code
"""

import os
from flask import Flask, jsonify, request, render_template
from werkzeug.exceptions import HTTPException

from models import Inventaris, ValidasiError

app = Flask(__name__)
app.json.sort_keys = False
inventaris = Inventaris()


def seed_data():
    """Data awal agar aplikasi langsung bisa didemokan."""
    inventaris.buat_produk({"nama": "Roti Tawar", "harga": 12000, "stok": 20,
                            "kategori": "makanan", "kadaluarsa": "2027-12-31"})
    inventaris.buat_produk({"nama": "Susu UHT", "harga": 6000, "stok": 3,
                            "kategori": "makanan", "kadaluarsa": "2020-01-01"})
    inventaris.buat_produk({"nama": "Headphone Bluetooth", "harga": 150000, "stok": 8,
                            "kategori": "elektronik", "garansi_bulan": 12})
    inventaris.buat_produk({"nama": "Kabel USB", "harga": 15000, "stok": 0,
                            "kategori": "elektronik", "garansi_bulan": 6})
    inventaris.buat_produk({"nama": "Buku Tulis", "harga": 5000, "stok": 50,
                            "kategori": "umum"})


seed_data()


# ------------------------- Halaman Web (Frontend) -------------------------
@app.route("/")
def beranda():
    return render_template("index.html")


# ------------------------------- Endpoint API -------------------------------
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "layanan": "API Inventaris Toko"}), 200


@app.route("/api/produk", methods=["GET"])
def daftar_produk():
    kategori = request.args.get("kategori")
    cari = request.args.get("cari")
    hasil = inventaris.semua(kategori, cari)
    return jsonify({"jumlah": len(hasil), "data": [p.to_dict() for p in hasil]}), 200


@app.route("/api/produk/<int:id_produk>", methods=["GET"])
def detail_produk(id_produk):
    produk = inventaris.ambil(id_produk)
    if produk is None:
        return jsonify({"error": "Not Found",
                        "pesan": f"Produk dengan id {id_produk} tidak ditemukan."}), 404
    return jsonify(produk.to_dict()), 200


@app.route("/api/produk", methods=["POST"])
def tambah_produk():
    payload = request.get_json(silent=True)  # None jika JSON rusak / kosong
    if payload is None:
        raise ValidasiError("Body harus berupa JSON yang valid.")
    produk = inventaris.buat_produk(payload)
    return jsonify({"pesan": "Produk berhasil ditambahkan.", "data": produk.to_dict()}), 201


@app.route("/api/produk/<int:id_produk>", methods=["PUT"])
def ubah_produk(id_produk):
    payload = request.get_json(silent=True)
    if payload is None:
        raise ValidasiError("Body harus berupa JSON yang valid.")
    produk = inventaris.ubah(id_produk, payload)
    if produk is None:
        return jsonify({"error": "Not Found",
                        "pesan": f"Produk dengan id {id_produk} tidak ditemukan."}), 404
    return jsonify({"pesan": "Produk berhasil diubah.", "data": produk.to_dict()}), 200


@app.route("/api/produk/<int:id_produk>", methods=["DELETE"])
def hapus_produk(id_produk):
    produk = inventaris.hapus(id_produk)
    if produk is None:
        return jsonify({"error": "Not Found",
                        "pesan": f"Produk dengan id {id_produk} tidak ditemukan."}), 404
    return jsonify({"pesan": f"Produk '{produk.nama}' berhasil dihapus."}), 200


@app.route("/api/statistik", methods=["GET"])
def statistik():
    return jsonify(inventaris.statistik()), 200


# ----------------------------- Error Handling -----------------------------
@app.errorhandler(ValidasiError)
def handle_validasi(e):
    return jsonify({"error": "Bad Request", "pesan": str(e)}), 400


@app.errorhandler(HTTPException)
def handle_http(e):
    # Menangani 404 (URL salah), 405 (method salah), dll. dalam format JSON
    return jsonify({"error": e.name, "pesan": e.description}), e.code


@app.errorhandler(Exception)
def handle_server_error(e):
    # Jaring pengaman terakhir supaya aplikasi tidak crash
    app.logger.exception("Kesalahan tak terduga")
    return jsonify({"error": "Internal Server Error",
                    "pesan": "Terjadi kesalahan pada server."}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
