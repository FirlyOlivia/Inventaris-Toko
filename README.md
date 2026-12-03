# Inventaris Toko – REST API (Python Flask + Docker)

## Identitas Mahasiswa
- **Nama  :** (Firly Olivia Riyanti)
- **NIM   :** (2371020073)
- **Kelas :** (A)
- **Repositori GitHub :** (https://github.com/FirlyOlivia/Inventaris-Toko.git)
- **Video Tutorial (Google Drive) :** ("https://drive.google.com/drive/folders/1uHcWmgoAdBSCZaCh1aw-GnKpVk89p8H_?usp=sharing")

## Deskripsi
Aplikasi manajemen inventaris toko berbasis web. Backend berupa RESTful API (JSON) dan
frontend sederhana (HTML + fetch API) yang mengonsumsi API tersebut. Aplikasi dibungkus dengan Docker.

## Fitur Sesuai Rubrik
| Komponen | Implementasi |
|---|---|
| Variabel, tipe data, operator | `models.py` (int, float, str, bool, date) |
| Percabangan | `status_stok()` (if-elif-else), factory `buat_produk()` |
| Perulangan | `for` di `semua()`, `while` di `statistik()` |
| Struktur data | `dict` (penyimpanan produk), `list` (hasil), `dict` (JSON) |
| OOP – Encapsulation | atribut private `_nama`, `_harga`, `_stok` + property/setter validasi |
| OOP – Inheritance | `ProdukMakanan`, `ProdukElektronik` mewarisi `Produk` |
| OOP – Polymorphism | `hitung_harga_jual()` & `info_tambahan()` di-override |
| REST API + JSON | `app.py` (GET, POST, PUT, DELETE) |
| Error handling | try/except/`errorhandler`, status 400, 404, 405, 500 |
| Docker | `Dockerfile` (+ `docker-compose.yml` sebagai nilai tambah) |

## Struktur Proyek
```
inventaris-toko/
├── app.py               # Flask: routing API & error handler
├── models.py            # Class OOP & logika bisnis
├── templates/index.html # Frontend
├── tests/test_api.py    # Unit test
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Menjalankan Tanpa Docker
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   | Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Buka http://localhost:5000

## Menjalankan Dengan Docker
```bash
docker build -t inventaris-toko .
docker run -d -p 5000:5000 --name inventaris-toko inventaris-toko
```
Buka http://localhost:5000  (hentikan: `docker stop inventaris-toko`)

Atau dengan compose: `docker compose up --build`

## Endpoint API
| Method | URL | Keterangan |
|---|---|---|
| GET | `/api/health` | Cek layanan |
| GET | `/api/produk?kategori=&cari=` | Daftar produk |
| GET | `/api/produk/{id}` | Detail produk |
| POST | `/api/produk` | Tambah produk |
| PUT | `/api/produk/{id}` | Ubah produk |
| DELETE | `/api/produk/{id}` | Hapus produk |
| GET | `/api/statistik` | Ringkasan inventaris |

### Contoh Request
```bash
curl -X POST http://localhost:5000/api/produk \
  -H "Content-Type: application/json" \
  -d '{"nama":"Keyboard","harga":200000,"stok":5,"kategori":"elektronik","garansi_bulan":12}'
```

### Simulasi Error (untuk demo video)
```bash
# 400 - nama kosong
curl -X POST http://localhost:5000/api/produk -H "Content-Type: application/json" \
  -d '{"nama":"","harga":1000,"stok":1,"kategori":"umum"}'

# 400 - tipe data salah
curl -X POST http://localhost:5000/api/produk -H "Content-Type: application/json" \
  -d '{"nama":"X","harga":"mahal","stok":1,"kategori":"umum"}'

# 400 - JSON rusak
curl -X POST http://localhost:5000/api/produk -H "Content-Type: application/json" -d 'bukan json'

# 404 - id tidak ada
curl http://localhost:5000/api/produk/9999

# 405 - method salah
curl -X PATCH http://localhost:5000/api/produk
```

## Menjalankan Unit Test
```bash
python -m unittest discover -s tests -v
```
