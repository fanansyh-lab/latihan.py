# ===============================================================
# Deskripsi: Fungsi-fungsi untuk membersihkan dan menganalisis teks
# ===============================================================

def bersihkan_teks(teks):
    """Membersihkan teks dari spasi berlebih dan tanda baca"""
    # 1. Hapus spasi di awal & akhir (Slide 5)
    teks_bersih = teks.strip()

    # 2. Ubah ke huruf kecil semua agar seragam (Slide 5)
    teks_bersih = teks_bersih.lower()

    # 3. Hapus tanda baca (Slide 5 & 11)
    for tanda in [".", ",", "!", "?", "\n"]:
        teks_bersih = teks_bersih.replace(tanda, "")

    return teks_bersih


def hitung_vokal(teks):
    """Menghitung jumlah huruf vokal (Slide 10)"""
    vokal = 0
    # Loop setiap karakter dalam teks
    for huruf in teks.lower():
        if huruf in "aeiou":
            vokal += 1
    return vokal


def hitung_frekuensi_kata(teks):
    """Menghitung jumlah kemunculan setiap kata menggunakan Dictionary (Slide 11)"""
    daftar_kata = teks.split()  # Memecah teks menjadi list kata
    frekuensi = {}

    for kata in daftar_kata:
        # Menggabungkan materi Dictionary minggu lalu
        frekuensi[kata] = frekuensi.get(kata, 0) + 1

    return frekuensi


def cek_palindrome(teks):
    """Mengecek apakah teks adalah palindrome (dibaca sama dari depan & belakang)"""
    # 1. Bersihkan spasi
    teks_rapi = teks.replace(" ", "").lower()

    # 2. Gunakan trik slicing [::-1] untuk membalik string (Slide 4)
    teks_terbalik = teks_rapi[::-1]

    if teks_rapi == teks_terbalik:
        return True
    else:
        return False


def proses_csv(baris):
    """Memisahkan string CSV menjadi komponen data (Slide 7)"""
    # Memecah berdasarkan koma
    bagian = baris.split(",")

    # Format output menggunakan f-string (Slide 8)
    print(f"Nama  : {bagian[0]}")
    print(f"Umur  : {bagian[1]}")
    print(f"Prodi : {bagian[2]}")

    # Menggabungkan kembali dengan pemisah strip
    gabung = " - ".join(bagian)
    return gabung