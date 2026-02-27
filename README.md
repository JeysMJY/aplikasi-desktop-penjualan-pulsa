# 📱 Aplikasi Desktop Penjualan Pulsa (Python + PyQt6)

Aplikasi desktop sederhana namun powerful untuk mengelola penjualan pulsa & paket data, dibangun menggunakan Python, PyQt6, dan SQLite.
Aplikasi ini memiliki fitur lengkap mulai dari pengelolaan kasir, pelanggan, paket pulsa, hingga transaksi yang sudah terhubung secara otomatis dengan database.

## 🚀 Fitur Utama

### ✅ Manajemen Transaksi

Tambah, edit, dan filter transaksi berdasarkan nama pelanggan & operator.

Navigasi data antar baris (Prev / Next).

Tanggal transaksi otomatis mengikuti format yyyy-mm-dd.

### ✅ Manajemen Paket

Menampilkan dan mengedit daftar paket:

Nama paket

Operator

Harga

### ✅ Manajemen Pelanggan

Menyimpan data:

Nama pelanggan

Nomor telepon

### ✅ Manajemen Kasir

Menyimpan daftar kasir yang melakukan transaksi.

### ✅ Database SQLite Otomatis

Database penjualan_pulsa.sqlite dibuat otomatis.

Data dummy (seeding) ditambahkan bila database kosong.

Terdapat relasi antar tabel menggunakan foreign key.

## 📦 Struktur Database

Aplikasi ini menggunakan 4 tabel inti:

1. kasir

| Kolom      | Tipe         |
| ---------- | ------------ |
| id_kasir   | INTEGER (PK) |
| nama_kasir | TEXT         |

2. detail_user (Pelanggan)

| Kolom        | Tipe         |
| ------------ | ------------ |
| id_user      | INTEGER (PK) |
| nama_user    | TEXT         |
| no_telp_user | TEXT         |

3. paket

| Kolom      | Tipe         |
| ---------- | ------------ |
| id_paket   | INTEGER (PK) |
| nama_paket | TEXT         |
| operator   | TEXT         |
| harga      | INTEGER      |

4. detail_transaksi

| Kolom        | Tipe         |
| ------------ | ------------ |
| id_transaksi | INTEGER (PK) |
| id_kasir     | INTEGER (FK) |
| id_user      | INTEGER (FK) |
| id_paket     | INTEGER (FK) |
| tanggal      | TEXT         |

## 🖥️ Cara Menjalankan Aplikasi

1. Pastikan Python Sudah Terinstall

Versi Python: 3.9.0

2. Install Dependensi

```
pip install PyQt6
```

3. Jalankan Program

```
python main.py
```

Database penjualan_pulsa.sqlite akan otomatis dibuat beserta data seed awal.

## 📁 Struktur File

```
aplikasi-desktop-penjualan-pulsa/
│── main.py                # program utama
│── penjualan_pulsa.sqlite # dibuat otomatis
│── README.md              # dokumentasi

```

## 📸 Tampilan UI

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)
