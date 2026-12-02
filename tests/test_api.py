import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import app  # noqa: E402


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.c = app.test_client()

    def test_health(self):
        self.assertEqual(self.c.get("/api/health").status_code, 200)

    def test_daftar(self):
        r = self.c.get("/api/produk")
        self.assertEqual(r.status_code, 200)
        self.assertGreaterEqual(r.get_json()["jumlah"], 5)

    def test_tambah_valid(self):
        r = self.c.post("/api/produk", json={"nama": "Pulpen", "harga": 3000,
                                             "stok": 10, "kategori": "umum"})
        self.assertEqual(r.status_code, 201)

    def test_tambah_kosong_400(self):
        r = self.c.post("/api/produk", json={"nama": "", "harga": 1, "stok": 1, "kategori": "umum"})
        self.assertEqual(r.status_code, 400)

    def test_tipe_data_salah_400(self):
        r = self.c.post("/api/produk", json={"nama": "X", "harga": "mahal", "stok": 1, "kategori": "umum"})
        self.assertEqual(r.status_code, 400)

    def test_json_rusak_400(self):
        r = self.c.post("/api/produk", data="bukan json", content_type="application/json")
        self.assertEqual(r.status_code, 400)

    def test_not_found_404(self):
        self.assertEqual(self.c.get("/api/produk/9999").status_code, 404)
        self.assertEqual(self.c.get("/api/tidak-ada").status_code, 404)

    def test_method_salah_405(self):
        self.assertEqual(self.c.patch("/api/produk").status_code, 405)

    def test_polymorphism_kadaluarsa(self):
        susu = self.c.get("/api/produk/2").get_json()
        self.assertTrue(susu["sudah_kadaluarsa"])
        self.assertEqual(susu["harga_jual"], round(round(6000 * 1.15) * 0.5))

    def test_ubah_dan_hapus(self):
        r = self.c.post("/api/produk", json={"nama": "Tmp", "harga": 1000, "stok": 1, "kategori": "umum"})
        pid = r.get_json()["data"]["id"]
        self.assertEqual(self.c.put(f"/api/produk/{pid}", json={"stok": 7}).status_code, 200)
        self.assertEqual(self.c.delete(f"/api/produk/{pid}").status_code, 200)
        self.assertEqual(self.c.delete(f"/api/produk/{pid}").status_code, 404)


if __name__ == "__main__":
    unittest.main()
