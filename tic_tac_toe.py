# PROJECT AKHIR - ALGORITMA DAN PEMROGRAMAN DASAR
# TIC-TAC-TOE: PERMAINAN DUA PEMAIN | KELOMPOK 4
# Array Dua Dimensi (list bersarang) pada Python
# Jalankan: python tic_tac_toe_kelompok4.py

UKURAN = 3
KOSONG = "-"
SIMBOL_PEMAIN = ("X", "O")


def buat_papan():
    """Membuat matriks 3 x 3 yang seluruh kotaknya masih kosong."""
    # Setiap list di dalam list utama mewakili satu baris.
    # List comprehension membuat tiga baris yang berdiri sendiri.
    return [[KOSONG for kolom in range(UKURAN)]
            for baris in range(UKURAN)]


def tampilkan_papan(papan):
    """Menampilkan matriks dan nomor untuk kotak yang masih kosong."""
    print("\n          PAPAN TIC-TAC-TOE")
    print("       +-----+-----+-----+")
    nomor = 1

    # Perulangan luar menelusuri baris, perulangan dalam menelusuri kolom.
    for baris in range(UKURAN):
        print("       |", end="")
        for kolom in range(UKURAN):
            isi = papan[baris][kolom]
            tampilan = str(nomor) if isi == KOSONG else isi
            print(f"  {tampilan}  |", end="")
            nomor += 1
        print()
        print("       +-----+-----+-----+")


def baca_posisi(papan, pemain):
    """Memvalidasi pilihan 1-9 dan mengembalikan indeks baris serta kolom."""
    while True:
        masukan = input(
            f"Giliran Pemain {pemain}. Pilih posisi (1-9): "
        ).strip()

        # Masukan harus berupa angka.
        if not masukan.isdigit():
            print("Input tidak valid. Masukkan angka 1 sampai 9.")
            continue

        posisi = int(masukan)

        # Nomor posisi harus berada di dalam papan.
        if posisi < 1 or posisi > 9:
            print("Posisi di luar papan. Pilih angka 1 sampai 9.")
            continue

        # Mengubah nomor 1-9 menjadi indeks matriks 0-2.
        indeks = posisi - 1
        baris = indeks // UKURAN
        kolom = indeks % UKURAN

        # Kotak yang telah ditempati tidak boleh dipilih kembali.
        if papan[baris][kolom] != KOSONG:
            print("Kotak sudah terisi. Silakan pilih posisi lain.")
            continue

        return baris, kolom


def cek_pemenang(papan, pemain):
    """Memeriksa tiga baris, tiga kolom, dan dua diagonal."""

    # Horizontal: periksa tiga elemen pada setiap baris.
    for baris in range(UKURAN):
        if (papan[baris][0] == pemain and
                papan[baris][1] == pemain and
                papan[baris][2] == pemain):
            return True

    # Vertikal: periksa tiga elemen pada setiap kolom.
    for kolom in range(UKURAN):
        if (papan[0][kolom] == pemain and
                papan[1][kolom] == pemain and
                papan[2][kolom] == pemain):
            return True

    # Diagonal utama: kiri atas menuju kanan bawah.
    if (papan[0][0] == pemain and
            papan[1][1] == pemain and
            papan[2][2] == pemain):
        return True

    # Diagonal sekunder: kanan atas menuju kiri bawah.
    if (papan[0][2] == pemain and
            papan[1][1] == pemain and
            papan[2][0] == pemain):
        return True

    return False


def papan_penuh(papan):
    """Mengembalikan True jika tidak ada lagi kotak kosong."""
    for baris in range(UKURAN):
        for kolom in range(UKURAN):
            if papan[baris][kolom] == KOSONG:
                return False
    return True


def mainkan_permainan():
    """Menjalankan satu ronde sampai salah satu pemain menang atau seri."""
    papan = buat_papan()
    pemain = SIMBOL_PEMAIN[0]  # Pemain X memulai permainan.

    print("\nPermainan dimulai. Pemain X bermain terlebih dahulu.")
    print("Pilih nomor kotak dari kiri ke kanan, atas ke bawah.")

    while True:
        tampilkan_papan(papan)
        baris, kolom = baca_posisi(papan, pemain)

        # Menyimpan simbol pada elemen matriks yang dipilih.
        papan[baris][kolom] = pemain

        # Periksa kemenangan setelah langkah yang valid.
        if cek_pemenang(papan, pemain):
            tampilkan_papan(papan)
            print(f"PEMAIN {pemain} MENANG!")
            break

        # Jika belum menang dan seluruh kotak penuh, hasilnya seri.
        if papan_penuh(papan):
            tampilkan_papan(papan)
            print("PERMAINAN SERI. Seluruh kotak telah terisi.")
            break

        # Mengganti giliran pemain.
        pemain = "O" if pemain == "X" else "X"


def main():
    """Mengatur menu utama, pengulangan ronde, dan proses keluar."""
    while True:
        print("\n===================================")
        print("       TIC-TAC-TOE - 2 PEMAIN")
        print("===================================")
        print("1. Mulai permainan")
        print("0. Keluar")
        pilihan = input("Masukkan pilihan (1/0): ").strip()

        if pilihan == "1":
            mainkan_permainan()

            while True:
                ulang = input("Main lagi? (y/n): ").strip().lower()
                if ulang == "y":
                    break
                elif ulang == "n":
                    print("Terima kasih telah bermain.")
                    return
                else:
                    print("Pilihan tidak valid. Masukkan y atau n.")

        elif pilihan == "0":
            print("Program selesai. Terima kasih.")
            break
        else:
            print("Pilihan menu tidak tersedia. Masukkan 1 atau 0.")


if __name__ == "__main__":
    main()
