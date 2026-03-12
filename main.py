furniture_list = []

def tampilkan_menu():
    print("\nManajemen Furnitur WeBestore")
    print("1. Tambah Furnitur Baru")
    print("2. Lihat Semua Furnitur")
    print("3. Lihat Furnitur Tertentu berdasarkan Range Index")
    print("4. Ubah Furnitur")
    print("5. Hapus Furnitur")
    print("6. Hapus Semua Furnitur")
    print("7. Keluar")

def lihat_semua():
    if len(furniture_list) == 0:
        print("Tidak ada furnitur dalam daftar.")
    else:
        print("Daftar furnitur:")
        for i, item in enumerate(furniture_list):
            print(f"{i + 1}. {item}")

def tambah_furnitur():
    while True:
        nama = input("Masukkan nama furnitur (antara 5 dan 20 karakter): ")
        if 5 <= len(nama) <= 20:
            furniture_list.append(nama)
            print("Data berhasil ditambahkan!")
            break
        else:
            print("Input tidak valid. Nama harus antara 5 dan 20 karakter. Silakan coba lagi.")

def lihat_tertentu():
    if len(furniture_list) == 0:
        print("Tidak ada furnitur dalam daftar.")
        return

    lihat_semua()
    n = len(furniture_list)

    while True:
        try:
            awal = int(input(f"Masukkan index awal (1 sampai {n}): "))
            if awal < 1 or awal > n:
                print(f"Index awal tidak valid. Masukkan nilai antara 1 dan {n}.")
            else:
                break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    while True:
        try:
            akhir = int(input(f"Masukkan index akhir ({awal} sampai {n}): "))
            if akhir < awal or akhir > n:
                print(f"Index akhir tidak valid. Masukkan nilai antara {awal} dan {n}.")
            else:
                break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    print(f"Furnitur dari index {awal} sampai {akhir} adalah:")
    terpilih = furniture_list[awal - 1:akhir]
    for i, item in enumerate(terpilih):
        print(f"{awal + i}. {item}")

def ubah_furnitur():
    if len(furniture_list) == 0:
        print("Tidak ada furnitur dalam daftar.")
        return

    lihat_semua()
    n = len(furniture_list)

    while True:
        try:
            index = int(input(f"Masukkan nomor furnitur yang ingin diubah (1 sampai {n}): "))
            if index < 1 or index > n:
                print(f"Index tidak valid. Masukkan angka antara 1 dan {n}.")
            else:
                break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    while True:
        nama_baru = input("Masukkan nama baru (antara 5 dan 20 karakter): ")
        if 5 <= len(nama_baru) <= 20:
            furniture_list[index - 1] = nama_baru
            print("Furnitur berhasil diubah!")
            break
        else:
            print("Input tidak valid. Nama harus antara 5 dan 20 karakter. Silakan coba lagi.")

def hapus_furnitur():
    if len(furniture_list) == 0:
        print("Tidak ada furnitur dalam daftar.")
        return

    lihat_semua()
    n = len(furniture_list)

    while True:
        try:
            index = int(input(f"Masukkan nomor furnitur yang ingin dihapus (1 sampai {n}): "))
            if index < 1 or index > n:
                print(f"Index tidak valid. Masukkan angka antara 1 dan {n}.")
            else:
                break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    furniture_list.pop(index - 1)
    print("Furnitur berhasil dihapus!")

def hapus_semua():
    furniture_list.clear()
    print("Semua furnitur telah dihapus.")

# Perulangan utama
while True:
    tampilkan_menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_furnitur()
    elif pilihan == "2":
        lihat_semua()
    elif pilihan == "3":
        lihat_tertentu()
    elif pilihan == "4":
        ubah_furnitur()
    elif pilihan == "5":
        hapus_furnitur()
    elif pilihan == "6":
        hapus_semua()
    elif pilihan == "7":
        print("Keluar dari program. Sampai jumpa!")
        break
    else:
        print("Pilihan tidak valid. Silakan pilih antara 1 dan 7.")