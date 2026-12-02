"""
models.py
Modul logika bisnis: class Produk dan turunannya (OOP) + class Inventaris.

Pilar OOP yang diterapkan:
1. Encapsulation  -> atribut private (_nama, _harga, _stok) diakses lewat property + validasi
2. Inheritance    -> ProdukMakanan & ProdukElektronik mewarisi class Produk
3. Polymorphism   -> method hitung_harga_jual() & info_tambahan() di-override tiap subclass
"""

from datetime import date, datetime


class ValidasiError(ValueError):
    """Error khusus untuk input yang tidak valid (dipetakan ke HTTP 400)."""


class Produk:
    """Class induk (base class) untuk semua produk di toko."""

    KATEGORI = "Umum"
    MARGIN = 0.10  # margin keuntungan default 10%

    def __init__(self, id_produk, nama, harga, stok):
        self._id = id_produk
        # Memakai setter agar validasi tetap berjalan (encapsulation)
        self.nama = nama
        self.harga = harga
        self.stok = stok

    # ---------- Encapsulation: property getter & setter ----------
    @property
    def id(self):
        return self._id

    @property
    def nama(self):
        return self._nama

    @nama.setter
    def nama(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValidasiError("Nama produk wajib diisi (tidak boleh kosong).")
        self._nama = nilai.strip()

    @property
    def harga(self):
        return self._harga

    @harga.setter
    def harga(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, (int, float)):
            raise ValidasiError("Harga harus berupa angka.")
        if nilai <= 0:
            raise ValidasiError("Harga harus lebih besar dari 0.")
        self._harga = nilai

    @property
    def stok(self):
        return self._stok

    @stok.setter
    def stok(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int):
            raise ValidasiError("Stok harus berupa bilangan bulat.")
        if nilai < 0:
            raise ValidasiError("Stok tidak boleh negatif.")
        self._stok = nilai

    # ---------- Method bisnis ----------
    def hitung_harga_jual(self):
        """Harga jual = harga modal + margin. Di-override oleh subclass."""
        return round(self._harga * (1 + self.MARGIN))

    def info_tambahan(self):
        """Info khusus tiap jenis produk. Di-override oleh subclass."""
        return {}

    def status_stok(self):
        """Percabangan if-elif-else untuk menentukan status stok."""
        if self._stok == 0:
            return "HABIS"
        elif self._stok <= 5:
            return "MENIPIS"
        else:
            return "AMAN"

    def to_dict(self):
        """Mengubah object menjadi dictionary agar bisa dijadikan JSON."""
        data = {
            "id": self._id,
            "nama": self._nama,
            "kategori": self.KATEGORI,
            "harga_modal": self._harga,
            "harga_jual": self.hitung_harga_jual(),
            "stok": self._stok,
            "status_stok": self.status_stok(),
        }
        data.update(self.info_tambahan())
        return data


class ProdukMakanan(Produk):
    """Inheritance: produk makanan punya tanggal kadaluarsa."""

    KATEGORI = "Makanan"
    MARGIN = 0.15

    def __init__(self, id_produk, nama, harga, stok, kadaluarsa):
        super().__init__(id_produk, nama, harga, stok)
        self.kadaluarsa = kadaluarsa

    @property
    def kadaluarsa(self):
        return self._kadaluarsa

    @kadaluarsa.setter
    def kadaluarsa(self, nilai):
        try:
            self._kadaluarsa = datetime.strptime(str(nilai), "%Y-%m-%d").date()
        except ValueError:
            raise ValidasiError("Format kadaluarsa harus YYYY-MM-DD, contoh: 2027-01-31.")

    def sudah_kadaluarsa(self):
        return self._kadaluarsa < date.today()

    # Polymorphism: harga diskon 50% jika sudah kadaluarsa
    def hitung_harga_jual(self):
        harga = super().hitung_harga_jual()
        return round(harga * 0.5) if self.sudah_kadaluarsa() else harga

    def info_tambahan(self):
        return {
            "kadaluarsa": self._kadaluarsa.isoformat(),
            "sudah_kadaluarsa": self.sudah_kadaluarsa(),
        }


class ProdukElektronik(Produk):
    """Inheritance: produk elektronik punya masa garansi (bulan)."""

    KATEGORI = "Elektronik"
    MARGIN = 0.20

    def __init__(self, id_produk, nama, harga, stok, garansi_bulan):
        super().__init__(id_produk, nama, harga, stok)
        self.garansi_bulan = garansi_bulan

    @property
    def garansi_bulan(self):
        return self._garansi_bulan

    @garansi_bulan.setter
    def garansi_bulan(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai < 0:
            raise ValidasiError("Garansi (bulan) harus bilangan bulat >= 0.")
        self._garansi_bulan = nilai

    def info_tambahan(self):
        return {"garansi_bulan": self._garansi_bulan}


class Inventaris:
    """Mengelola kumpulan produk memakai struktur data dictionary & list."""

    def __init__(self):
        self._data = {}       # dictionary: id -> object Produk
        self._counter = 0

    def _id_baru(self):
        self._counter += 1
        return self._counter

    def buat_produk(self, payload):
        """Factory: membuat object produk sesuai kategori dari JSON."""
        if not isinstance(payload, dict):
            raise ValidasiError("Body harus berupa objek JSON.")

        # Validasi field wajib
        wajib = ["nama", "harga", "stok", "kategori"]
        kosong = [f for f in wajib if f not in payload or payload[f] in (None, "")]
        if kosong:
            raise ValidasiError("Field wajib belum diisi: " + ", ".join(kosong))

        kategori = str(payload["kategori"]).strip().lower()
        pid = self._id_baru()
        try:
            if kategori == "makanan":
                if not payload.get("kadaluarsa"):
                    raise ValidasiError("Produk makanan wajib punya field 'kadaluarsa'.")
                produk = ProdukMakanan(pid, payload["nama"], payload["harga"],
                                       payload["stok"], payload["kadaluarsa"])
            elif kategori == "elektronik":
                produk = ProdukElektronik(pid, payload["nama"], payload["harga"],
                                          payload["stok"], payload.get("garansi_bulan", 0))
            elif kategori == "umum":
                produk = Produk(pid, payload["nama"], payload["harga"], payload["stok"])
            else:
                raise ValidasiError("Kategori harus: makanan, elektronik, atau umum.")
        except ValidasiError:
            self._counter -= 1  # batalkan id jika gagal
            raise

        self._data[pid] = produk
        return produk

    def semua(self, kategori=None, cari=None):
        hasil = []
        for p in self._data.values():          # perulangan for
            if kategori and p.KATEGORI.lower() != kategori.lower():
                continue
            if cari and cari.lower() not in p.nama.lower():
                continue
            hasil.append(p)
        return hasil

    def ambil(self, id_produk):
        return self._data.get(id_produk)

    def ubah(self, id_produk, payload):
        produk = self.ambil(id_produk)
        if produk is None:
            return None
        if not isinstance(payload, dict) or not payload:
            raise ValidasiError("Body JSON tidak boleh kosong.")
        # Setter dipakai sehingga validasi otomatis berjalan
        if "nama" in payload:
            produk.nama = payload["nama"]
        if "harga" in payload:
            produk.harga = payload["harga"]
        if "stok" in payload:
            produk.stok = payload["stok"]
        if "kadaluarsa" in payload and isinstance(produk, ProdukMakanan):
            produk.kadaluarsa = payload["kadaluarsa"]
        if "garansi_bulan" in payload and isinstance(produk, ProdukElektronik):
            produk.garansi_bulan = payload["garansi_bulan"]
        return produk

    def hapus(self, id_produk):
        return self._data.pop(id_produk, None)

    def statistik(self):
        total_item = 0
        nilai_aset = 0
        per_kategori = {}
        habis = []
        i = 0
        daftar = list(self._data.values())
        while i < len(daftar):                  # perulangan while
            p = daftar[i]
            total_item += p.stok
            nilai_aset += p.harga * p.stok
            per_kategori[p.KATEGORI] = per_kategori.get(p.KATEGORI, 0) + 1
            if p.status_stok() == "HABIS":
                habis.append(p.nama)
            i += 1
        return {
            "jumlah_produk": len(daftar),
            "total_stok": total_item,
            "nilai_aset": nilai_aset,
            "produk_per_kategori": per_kategori,
            "produk_habis": habis,
        }
