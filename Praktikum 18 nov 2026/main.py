# ============================================================
# Deskripsi: Entry point (titik masuk) aplikasi. Menangani menu UI.
# ============================================================

# Mengambil fungsi dari file fitur.py
from fitur import tambah_mahasiswa, lihat_semua_data, cari_mahasiswa, lihat_statistik_set

def tampilkan_menu():
    print("\n" + "="*40)
    print("      SISTEM DATA NILAI MAHASISWA")
    print("="*40)
    print("1. Tambah Data Mahasiswa")
    print("2. Lihat Semua Data")
    print("3. Cari Mahasiswa (Berdasarkan NIM)")
    print("4. Lihat Statistik NIM (Fitur Set)")
    print("5. Keluar")
    print("="*40)

def jalankan_program():
    # [LOOPING] Program berjalan terus sampai user memilih keluar
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ").strip()

        # Memanggil fungsi dari file fitur.py
        if pilihan == "1":
            tambah_mahasiswa()
        elif pilihan == "2":
            lihat_semua_data()
        elif pilihan == "3":
            cari_mahasiswa()
        elif pilihan == "4":
            lihat_statistik_set()
        elif pilihan == "5":
            print("\nTerima kasih! Program selesai.")
            break # menghentikan loop
        else:
            print("[ERROR] Pilihan tidak valid! Masukkan angka 1-5.")

# Memastikan program hanya jalan jika dieksekusi langsung
if __name__ == "__main__":
    jalankan_program()