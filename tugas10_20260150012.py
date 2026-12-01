# Tuple: data statis kategori barang
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# List of Dictionary: database barang
data_barang = []

# Set: menyimpan semua id_barang yang unik
set_id_terdaftar = set()


def pilih_kategori():
    """Menampilkan pilihan kategori dari tuple lalu meminta user memilih."""
    print("Pilih kategori barang:")
    for i in range(len(KATEGORI_BARANG)):
        print(f"  {i + 1}. {KATEGORI_BARANG[i]}")

    while True:
        try:
            pilihan = int(input("Masukkan nomor kategori: "))
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                return KATEGORI_BARANG[pilihan - 1]
            else:
                print("Nomor kategori tidak tersedia, coba lagi!")
        except ValueError:
            print("Error: masukkan angka saja!")


def input_angka(pesan):
    """Meminta input angka, kalau huruf akan minta input ulang."""
    while True:
        try:
            angka = int(input(pesan))
            if angka < 0:
                print("Error: angka tidak boleh negatif!")
            else:
                return angka
        except ValueError:
            print("Error: hanya boleh memasukkan angka! Silakan input ulang.")


def tambah_barang():
    print("\n=== TAMBAH BARANG ===")
    id_barang = input("Masukkan ID Barang (contoh ELK-01): ").strip().upper()

    # Validasi pakai Set
    if id_barang in set_id_terdaftar:
        print(f"Error: ID {id_barang} sudah terdaftar! Barang gagal ditambahkan.")
        return

    if id_barang == "":
        print("Error: ID Barang tidak boleh kosong!")
        return

    nama = input("Masukkan Nama Barang: ").strip()
    harga = input_angka("Masukkan Harga: ")
    stok = input_angka("Masukkan Stok: ")
    kategori = pilih_kategori()

    barang_baru = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }

    data_barang.append(barang_baru)
    set_id_terdaftar.add(id_barang)
    print(f"Barang '{nama}' berhasil ditambahkan!")


def lihat_barang():
    print("\n=== DAFTAR SEMUA BARANG ===")

    if len(data_barang) == 0:
        print("Belum ada barang di inventaris.")
        return

    print("-" * 82)
    print(f"{'No':<4}{'ID':<10}{'Nama':<22}{'Harga':>15}{'Stok':>6}  {'Kategori':<12}{'Keterangan'}")
    print("-" * 82)

    nomor = 1
    for barang in data_barang:
        keterangan = ""
        if barang["stok"] < 3:
            keterangan = "Stok Menipis"

        print(f"{nomor:<4}{barang['id_barang']:<10}{barang['nama']:<22}"
              f"Rp{barang['harga']:>13,}{barang['stok']:>6}  "
              f"{barang['kategori']:<12}{keterangan}")
        nomor += 1

    print("-" * 82)
    print(f"Total jenis barang: {len(data_barang)}")


def hapus_barang():
    print("\n=== HAPUS BARANG ===")
    id_hapus = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()

    # Cari barang di dalam list
    barang_ditemukan = None
    for barang in data_barang:
        if barang["id_barang"] == id_hapus:
            barang_ditemukan = barang
            break

    if barang_ditemukan is None:
        print("Barang tidak ditemukan")
    else:
        data_barang.remove(barang_ditemukan)   # hapus dari list
        set_id_terdaftar.discard(id_hapus)     # hapus dari set
        print(f"Barang '{barang_ditemukan['nama']}' (ID: {id_hapus}) berhasil dihapus!")


def tampilkan_menu():
    print("\n" + "=" * 40)
    print("   INVENTARIS TOKO ELEKTRONIK MAJU JAYA")
    print("=" * 40)
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")
    print("=" * 40)


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("\nTerima kasih sudah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid, masukkan angka 1-4!")


main()