# =================================================
# Deskripsi: Program utama untuk menjalankan menu
# =================================================

# Import fungsi dari file proses_teks.py
from proses_teks import bersihkan_teks, hitung_vokal, hitung_frekuensi_kata, cek_palindrome, proses_csv
# Import data dari file data_teks.py
from data_teks import komentar_mentah, baris_csv, artikel_ai

def tampilkan_menu():
    print("\n" + "="*45)
    print("  APLIKASI ANALISIS TEKS SEDERHANA")
    print("="*45)
    print("1. Bersihkan Teks Komentar (Cleaning)")
    print("2. Analisis Teks Artikel (Vokal & Kata)")
    print("3. Proses Data CSV (Split & Join)")
    print("4. Cek Teks Palindrome")
    print("5. Input Teks Manual (Validasi)")
    print("6. Keluar")
    print("="*45)

def jalankan_program():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == '1':
            print("\n---TEKS ASLI---")
            print(f"'{komentar_mentah}'")

            hasil = bersihkan_teks(komentar_mentah)

            print("\n---TEKS SETELAH DIBERSIHKAN---")
            print(f"'{hasil}'")

        elif pilihan == '2':
            print("\n--- ANALISIS ARTIKEL AI ---")
            teks_bersih = bersihkan_teks(artikel_ai)

            # Hitung Vokal
            total_vokal = hitung_vokal(teks_bersih)
            print(f"Total Huruf Vokal: {total_vokal}")

            # Hitung Frekuensi Kata
            frekuensi = hitung_frekuensi_kata(teks_bersih)
            print("\nFrekuensi Kata (Top 5):")

            # Mengurutkan dictionary berdasarkan nilai terbanyak (materi lanjutan)
            kata_terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

            # Tampilkan 5 kata teratas
            for kata, jumlah in kata_terurut[:5]:
                print(f"- '{kata}': {jumlah} kali")

        elif pilihan == '3':
            print("\n--- PROSES BARIS CSV ---")
            print(f"Data Mentah: {baris_csv}")
            print("Hasil Ekstraksi:")

            hasil_gabung = proses_csv(baris_csv)
            print(f"Format Gabung: {hasil_gabung}")

        elif pilihan == '4':
            print("\n--- CEK PALINDROME ---")
            teks_user = input("Masukkan kata/kalimat: ")

            if cek_palindrome(teks_user):
                print("Teks tersebut adalah palindrome.")
            else:
                print("Teks tersebut bukan palindrome.")

        elif pilihan == '5':
            print("\n--- INPUT MANUAL DENGAN VALIDASI ---")
            nama = input("masukkan nama (boleh pakai spasi, tanpa angka/simbol)").strip()

            nama_tanpa_spasi = nama.replace(" ", "")

            # validasi: cek apakah kosong, DAN cek apakah sisanya hanya huruf
            if nama_tanpa_spasi == "":
                print("[ERROR]Nama tidak boleh kosong!")
            elif nama_tanpa_spasi.isalpha():
                # Format judul (slide 5) - otomatis mempertahankan spasi asli
                print(f"Halo, {nama.title()}! Nama valid.")
            else:
                print("[ERROR]Nama hanya boleh berisi huruf dan spasi. Angka/simbol tidak diizinkan!")

        elif pilihan == '6':
            print("Terimakasih! Program selesai.")
            break
        else:
            print("[ERROR] Pilihan tidak valid. Silakan pilih menu 1-6.")

# Menjalankan program utama
if __name__ == "__main__":
    jalankan_program()