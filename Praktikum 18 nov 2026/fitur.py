# ============================================================
# Deskripsi: Berisi fungsi-fungsi untuk mengolah data (CRUD)
# ============================================================

# Mengambil data dari file database.py
from database import PRODI, database_mahasiswa, set_nim_terdaftar

def tambah_mahasiswa():
    print("\n--- TAMBAH DATA MAHASISWA ---")
    nim = input("Masukkan NIM: ").strip()

    # [SET] Validasi NIM unik
    if nim in set_nim_terdaftar:
        print("[ERROR] NIM tersebut sudah terdaftar!")
        return
    if not nim:
        print("[ERROR] NIM tidak boleh kosong!")
        return

    nama = input("Masukkan Nama: ").strip()
    if not nama:
        print("[ERROR] Nama tidak boleh kosong!")
        return

   # [ERROR HANDLING] Menangkap error jika user tidak input angka
    while True:
        try:
            nilai_input = input("Masukkan Nilai (0-100): ")
            nilai = float(nilai_input)

            if nilai < 0 or nilai > 100:
                print("[ERROR] Nilai harus 0-100.")
                continue
            break

        except ValueError:
            print("[ERROR] Input tidak valid! Masukkan angka (contoh: 85.5).")

    # [DICTIONARY] Membuat record baru
    mahasiswa_baru = {
        "nim": nim,
        "nama": nama,
        "nilai": nilai,
        "prodi": PRODI[0]  # [TUPLE] Mengambil data dari tuple
    }

    # Memasukkan ke List dan Set
    database_mahasiswa.append(mahasiswa_baru)
    set_nim_terdaftar.add(nim)

    print(f"[SUKSES] Data {nama} berhasil ditambahkan!")


def lihat_semua_data():
    print("\n--- DAFTAR MAHASISWA ---")

    if len(database_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # [LOOPING] Mengiterasi list yang berisi Dictionary
    print(f"{'No':<4} | {'NIM':<10} | {'Nama':<20} | {'Nilai':<6} | {'Status':<10}")
    print("-" * 60)

    for i, mhs in enumerate(database_mahasiswa, start=1):
        status = "Lulus" if mhs["nilai"] >= 60 else "Tidak Lulus"
        print(f"{i:<4} | {mhs['nim']:<10} | {mhs['nama']:<20} | {mhs['nilai']:<6} | {status:<10}")

    print("-" * 60)


def cari_mahasiswa():
    print("\n--- CARI MAHASISWA ---")
    target_nim = input("Masukkan NIM yang dicari: ").strip()

    # [SET] Pengecekan cepat menggunakan Set
    if target_nim not in set_nim_terdaftar:
        print(f"[INFO] Mahasiswa dengan NIM {target_nim} tidak ditemukan.")
        return

    # [LOOPING & DICTIONARY] Mencari data di dalam List
    for mhs in database_mahasiswa:
        # Menggunakan .get() untuk keamanan (menghindari KeyError)
        if mhs.get("nim") == target_nim:
            print("\n[ DATA DITEMUKAN ]")
            print(f"NIM   : {mhs['nim']}")
            print(f"Nama  : {mhs['nama']}")
            print(f"Nilai : {mhs['nilai']}")
            return


def lihat_statistik_set():
    print("\n--- STATISTIK DATA ---")
    print(f"Total baris data : {len(database_mahasiswa)}")
    print(f"Total NIM unik   : {len(set_nim_terdaftar)}")

    print("\nDaftar NIM unik (dari set):")
    for i, nim in enumerate(set_nim_terdaftar, start=1):
        print(f"{i}. {nim}")