NAMA_FILE = "data_nilai.txt"


def tambah_data():
    print("\n=== TAMBAH DATA ===")
    nim = input("Masukkan NIM   : ").strip()
    nama = input("Masukkan Nama  : ").strip()

    # Validasi nilai harus berupa angka
    try:
        nilai = float(input("Masukkan Nilai : "))
    except ValueError:
        print("Error: Nilai harus berupa angka! Data tidak disimpan.")
        return

    # Mode 'a' (append) supaya data lama tidak hilang
    file = open(NAMA_FILE, "a")
    file.write(nim + "," + nama + "," + str(nilai) + "\n")
    file.close()

    print("Data berhasil disimpan!")


def lihat_data():
    print("\n=== LIHAT DATA ===")

    # Cek apakah file sudah ada
    try:
        file = open(NAMA_FILE, "r")
    except FileNotFoundError:
        print("File data_nilai.txt belum ada. Tambah data dulu ya!")
        return

    total_nilai = 0
    jumlah_data = 0

    # Header tabel
    print("-" * 50)
    print(f"{'No':<4}{'NIM':<15}{'Nama':<20}{'Nilai':>8}")
    print("-" * 50)

    # Baca file baris per baris
    for baris in file:
        baris = baris.strip()

        # Lewati baris kosong
        if baris == "":
            continue

        data = baris.split(",")
        nim = data[0]
        nama = data[1]
        nilai = float(data[2])

        jumlah_data += 1
        total_nilai += nilai

        print(f"{jumlah_data:<4}{nim:<15}{nama:<20}{nilai:>8.2f}")

    file.close()
    print("-" * 50)

    # Hitung rata-rata
    if jumlah_data == 0:
        print("File masih kosong, belum ada data.")
    else:
        rata_rata = total_nilai / jumlah_data
        print(f"Jumlah mahasiswa : {jumlah_data}")
        print(f"Rata-rata nilai  : {rata_rata:.2f}")


# ===== PROGRAM UTAMA =====
while True:
    print("\n===== MENU UTAMA =====")
    print("1. Tambah Data")
    print("2. Lihat Data")
    print("3. Keluar")
    pilihan = input("Pilih menu (1-3): ")

    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        lihat_data()
    elif pilihan == "3":
        print("Terima kasih, program selesai.")
        break
    else:
        print("Pilihan tidak valid, coba lagi.")