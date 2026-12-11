# Tic-Tac-Toe Python — Kelompok 4

Program permainan **Tic-Tac-Toe untuk dua pemain** yang dibuat menggunakan Python sebagai proyek akhir mata kuliah **Algoritma dan Pemrograman Dasar**.

Proyek ini menerapkan konsep **array dua dimensi (list bersarang)** untuk merepresentasikan papan permainan berukuran 3 × 3. Dua pemain, X dan O, bermain secara bergantian sampai salah satu pemain menang atau permainan berakhir seri.

---

## Informasi Proyek

| Keterangan | Detail |
|---|---|
| Nama proyek | Tic-Tac-Toe Python |
| Mata kuliah | Algoritma dan Pemrograman Dasar |
| Kelompok | 4 |
| Bahasa pemrograman | Python |
| Konsep utama | Array dua dimensi (nested list) |
| Ukuran papan | 3 × 3 |
| Jumlah pemain | 2 pemain |

### Contributors 

1. **Alfin Cahya Putra Wibowo**
2. **Fajar Pratama Al Mukson**
3. **Khesya Nurul Fadila**

---

## Fitur Program

- Permainan Tic-Tac-Toe untuk dua pemain, yaitu X dan O.
- Papan permainan berukuran 3 × 3 yang direpresentasikan menggunakan list bersarang.
- Pemain X mendapatkan giliran pertama, kemudian bergantian dengan pemain O.
- Validasi input agar pilihan berupa angka dan berada pada rentang 1–9.
- Validasi agar pemain tidak memilih kotak yang sudah terisi.
- Pemeriksaan kondisi menang secara horizontal, vertikal, dan diagonal.
- Pemeriksaan kondisi seri ketika seluruh kotak telah terisi tanpa pemenang.
- Menu untuk memulai permainan, bermain kembali, atau keluar dari program.

---

## Teknologi dan Konsep yang Digunakan

- **Python 3** sebagai bahasa pemrograman.
- **List bersarang (nested list)** untuk menyimpan kondisi setiap sel pada papan.
- **Perulangan** (`for` dan `while`) untuk menampilkan papan, menerima input, dan menjalankan permainan.
- **Percabangan** (`if`, `elif`, dan `else`) untuk validasi input serta menentukan hasil permainan.
- **Fungsi** untuk membagi program menjadi beberapa bagian dengan tanggung jawab yang jelas.
- **Operator aritmetika** untuk mengubah nomor posisi 1–9 menjadi indeks baris dan kolom.

---

## Struktur Repository

```text
tic-tac-toe/
│
├── README.md
├── tic_tac_toe.py
│
└── docs/
    ├── flowchart/
    │   ├── flowchart-menu.png
    │   └── flowchart-permainan.png
    │
    └── screenshots/
        ├── 01-tampilan-menu.png
        ├── 02-papan-permainan.png
        ├── 03-input-pemain.png
        ├── 04-validasi-input.png
        ├── 05-kemenangan-horizontal.png
        ├── 06-kemenangan-vertikal.png
        ├── 07-kemenangan-diagonal.png
        ├── 08-hasil-seri.png
        ├── 09-papan-penuh.png
        ├── 10-menu-bermain-kembali.png
        └── 11-keluar-program.png
```

---

## Flowchart

### 1. Flowchart Menu Utama

![Flowchart Menu Utama](docs/flowchart/flowchart-menu.png)

### 2. Flowchart Proses Permainan

![Flowchart Proses Permainan](docs/flowchart/flowchart-permainan.png)

---


## Aturan Permainan

1. Program menampilkan menu utama.
2. Pilih `1` untuk memulai permainan atau `0` untuk keluar.
3. Pemain X memulai permainan.
4. Pemain memilih nomor kotak dari 1 sampai 9.
5. Pemain O melanjutkan setelah giliran X, dan seterusnya.
6. Pemain dinyatakan menang apabila berhasil membentuk tiga simbol yang sama dalam satu baris, satu kolom, atau satu diagonal.
7. Jika seluruh kotak terisi dan tidak ada pemain yang menang, permainan dinyatakan seri.
8. Setelah satu ronde selesai, pemain dapat memilih untuk bermain kembali atau keluar.

Pemetaan nomor posisi pada papan:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

---

## Tujuan Pembelajaran

Melalui proyek ini, anggota kelompok mempraktikkan penerapan array dua dimensi dalam sebuah program interaktif. Proyek juga melatih penggunaan fungsi, perulangan, percabangan, validasi input, serta penyusunan logika untuk menentukan kondisi kemenangan dan hasil seri.

---

## Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan penyelesaian tugas akhir mata kuliah Algoritma dan Pemrograman Dasar.
