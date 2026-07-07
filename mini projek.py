import os

NAMA_FILE = "perpustakaan.txt"

data_buku = {}


# ==========================
# FILE PROCESSING
# ==========================

def simpan_file():
    with open(NAMA_FILE, "w") as file:
        for kode, buku in data_buku.items():
            file.write(
                f"{kode},{buku['judul']},{buku['penulis']},{buku['tahun']},{buku['status']}\n"
            )


def baca_file():
    if not os.path.exists(NAMA_FILE):
        return

    with open(NAMA_FILE, "r") as file:
        for baris in file:
            data = baris.strip().split(",")

            if len(data) == 5:
                kode, judul, penulis, tahun, status = data

                data_buku[kode] = {
                    "judul": judul,
                    "penulis": penulis,
                    "tahun": tahun,
                    "status": status
                }


# ==========================
# TAMBAH BUKU
# ==========================

def tambah_buku():
    kode = input("Masukkan Kode Buku: ")

    if kode in data_buku:
        print("Kode buku sudah ada!")
        return

    judul = input("Masukkan Judul Buku: ")
    penulis = input("Masukkan Penulis: ")
    tahun = input("Masukkan Tahun Terbit: ")

    data_buku[kode] = {
        "judul": judul,
        "penulis": penulis,
        "tahun": tahun,
        "status": "Tersedia"
    }

    simpan_file()
    print("Buku berhasil ditambahkan!")


# ==========================
# LIHAT BUKU
# ==========================

def lihat_buku():
    if not data_buku:
        print("Belum ada data buku.")
        return

    print("\n===== DAFTAR BUKU =====")

    for kode, buku in reversed(list(data_buku.items())):
        print(f"""
Kode    : {kode}
Judul   : {buku['judul']}
Penulis : {buku['penulis']}
Tahun   : {buku['tahun']}
Status  : {buku['status']}
""")


# ==========================
# CARI BUKU
# ==========================

def cari_buku():
    kata = input("Masukkan judul/kode buku: ").lower()

    ditemukan = False

    for kode, buku in reversed(list(data_buku.items())):
        if kata in kode.lower() or kata in buku["judul"].lower():
            print(f"""
Kode    : {kode}
Judul   : {buku['judul']}
Penulis : {buku['penulis']}
Tahun   : {buku['tahun']}
Status  : {buku['status']}
""")
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")


# ==========================
# EDIT BUKU
# ==========================

def edit_buku():
    kode = input("Masukkan kode buku: ")

    if kode not in data_buku:
        print("Buku tidak ditemukan!")
        return

    data_buku[kode]["judul"] = input("Judul baru: ")
    data_buku[kode]["penulis"] = input("Penulis baru: ")
    data_buku[kode]["tahun"] = input("Tahun baru: ")

    simpan_file()
    print("Data berhasil diperbarui!")


# ==========================
# HAPUS BUKU
# ==========================

def hapus_buku():
    kode = input("Masukkan kode buku: ")

    if kode in data_buku:
        del data_buku[kode]
        simpan_file()
        print("Data berhasil dihapus!")
    else:
        print("Buku tidak ditemukan!")


# ==========================
# PINJAM BUKU
# ==========================

def pinjam_buku():
    kode = input("Masukkan kode buku: ")

    if kode not in data_buku:
        print("Buku tidak ditemukan!")
        return

    if data_buku[kode]["status"] == "Dipinjam":
        print("Buku sedang dipinjam.")
        return

    data_buku[kode]["status"] = "Dipinjam"

    simpan_file()
    print("Buku berhasil dipinjam.")


# ==========================
# KEMBALIKAN BUKU
# ==========================

def kembalikan_buku():
    kode = input("Masukkan kode buku: ")

    if kode not in data_buku:
        print("Buku tidak ditemukan!")
        return

    data_buku[kode]["status"] = "Tersedia"

    simpan_file()
    print("Buku berhasil dikembalikan.")


# ==========================
# MENU
# ==========================

def tampil_menu():
    print("""
===== SISTEM PERPUSTAKAAN =====

1. Tambah Buku
2. Lihat Buku
3. Cari Buku
4. Edit Buku
5. Hapus Buku
6. Pinjam Buku
7. Kembalikan Buku
8. Keluar

==============================
""")


# ==========================
# MAIN PROGRAM
# ==========================

baca_file()

while True:
    tampil_menu()

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_buku()

    elif pilihan == "2":
        lihat_buku()

    elif pilihan == "3":
        cari_buku()

    elif pilihan == "4":
        edit_buku()

    elif pilihan == "5":
        hapus_buku()

    elif pilihan == "6":
        pinjam_buku()

    elif pilihan == "7":
        kembalikan_buku()

    elif pilihan == "8":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")