# Panduan Commit Git (minimal 5 commit bertahap)

Jalankan di folder proyek. Ganti USERNAME dengan akun GitHub kamu (buat repo publik kosong dulu di github.com).

```bash
git init
git branch -M main

git add .gitignore requirements.txt
git commit -m "chore: inisialisasi proyek, requirements, dan .gitignore"

git add models.py
git commit -m "feat: tambah class Produk, ProdukMakanan, ProdukElektronik (OOP)"

git add app.py
git commit -m "feat: tambah REST API Flask dengan endpoint CRUD dan statistik"

git add templates/
git commit -m "feat: tambah frontend yang mengonsumsi API JSON"

git add tests/
git commit -m "test: tambah unit test skenario normal dan error (400, 404, 405)"

git add Dockerfile docker-compose.yml .dockerignore
git commit -m "build: tambah Dockerfile dan docker-compose"

git add README.md PANDUAN_COMMIT_DAN_VIDEO.md
git commit -m "docs: tambah README berisi identitas, link, dan cara menjalankan"

git remote add origin https://github.com/USERNAME/inventaris-toko.git
git push -u origin main
```

# Skrip Video (10–15 menit)

**1. Pembukaan (±1 mnt)** – Sebut nama, NIM, kelas. Jelaskan: "Ini aplikasi inventaris toko berbasis REST API dengan Flask, dibungkus Docker."

**2. Kode & GitHub (±5 mnt)**
- Tunjukkan repo GitHub, struktur folder, dan riwayat commit.
- `models.py`: variabel & tipe data, `if-elif-else` di `status_stok()`, `for` di `semua()`, `while` di `statistik()`, `dict` & `list`.
- Encapsulation: atribut `_harga` + setter validasi.
- Inheritance: `ProdukMakanan(Produk)` dengan `super().__init__`.
- Polymorphism: `hitung_harga_jual()` di-override (diskon 50% bila kadaluarsa).

**3. Arsitektur & Error Handling (±4 mnt)**
- Gambarkan alur: Browser → request HTTP → Flask route → class Inventaris → response JSON.
- Demo di browser/Postman: GET `/api/produk`, POST produk baru.
- Demo error: nama kosong (400), harga "mahal" (400), id 9999 (404), PATCH (405).
- Tunjukkan `@app.errorhandler` di `app.py` dan jelaskan mengapa aplikasi tidak crash.

**4. Docker (±4 mnt)**
- Jelaskan tiap baris Dockerfile (FROM, WORKDIR, COPY, RUN, EXPOSE, CMD).
- Jalankan live: `docker build -t inventaris-toko .` lalu `docker run -d -p 5000:5000 inventaris-toko`.
- Buka http://localhost:5000, tambah & hapus produk, tampilkan `docker ps`.

**Tips:** rekam minimal 720p, pakai bahasa sendiri, latihan dulu, dan atur Google Drive ke "Anyone with the link – Viewer" (kalau terkunci, nilai dikurangi 10 poin).
