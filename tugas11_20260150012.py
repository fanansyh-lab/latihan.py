# ==========================================
# Variabel Global (Set Kata Sentimen)
# ==========================================
KATA_POSITIF = {"keren", "bagus", "suka", "cepat", "membantu"}
KATA_NEGATIF = {"lambat", "jelek", "error", "rusak", "membosankan"}

def bersihkan_teks(teks: str) -> str:
    """Membersihkan teks mentah menggunakan string methods."""
    bersih = teks.strip().lower()
    for tanda_baca in ["!", "?", ".", ","]:
        bersih = bersih.replace(tanda_baca, "")
    # Rapikan spasi ganda berlebih jika ada setelah tanda baca dihapus
    bersih = " ".join(bersih.split())
    return bersih

def tambah_ulasan(daftar_ulasan: list[str]) -> None:
    """Fitur 1: Input & Validasi Ulasan."""
    print("\n--- INPUT & VALIDASI ULASAN ---")
    raw_ulasan = input("Masukkan kalimat ulasan: ")
    hasil_bersih = bersihkan_teks(raw_ulasan)

    if not hasil_bersih:
        print("[ERROR] Ulasan tidak boleh kosong atau hanya berisi tanda baca/spasi. Data tidak disimpan.")
        return

    daftar_ulasan.append(hasil_bersih)
    print(f"[BERHASIL] Ulasan tersimpan: \"{hasil_bersih}\"")

def analisis_sentimen(daftar_ulasan: list[str]) -> None:
    """Fitur 2: Analisis Sentimen Sederhana."""
    print("\n--- ANALISIS SENTIMEN SEDERHANA ---")
    if not daftar_ulasan:
        print("[INFO] Belum ada ulasan tersimpan. Silakan input ulasan terlebih dahulu.")
        return

    skor_positif = 0
    skor_negatif = 0

    for ulasan in daftar_ulasan:
        kata_kata = ulasan.split()
        for kata in kata_kata:
            if kata in KATA_POSITIF:
                skor_positif += 1
            elif kata in KATA_NEGATIF:
                skor_negatif += 1

    print(f"Skor Positif : {skor_positif}")
    print(f"Skor Negatif : {skor_negatif}")

    if skor_positif > skor_negatif:
        print("Kesimpulan    : Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Kesimpulan    : Ulasan cenderung NEGATIF")
    else:
        print("Kesimpulan    : Ulasan cenderung NETRAL (skor seimbang)")

def ambil_semua_kata(daftar_ulasan: list[str]) -> list[str]:
    """Menggabungkan semua ulasan dan memecahnya menjadi list kata."""
    teks_gabungan = " ".join(daftar_ulasan)
    return teks_gabungan.split()

def kata_paling_sering(daftar_ulasan: list[str]) -> None:
    """Fitur 3: Kata Paling Sering Muncul (Word Frequency + Top 3)."""
    print("\n--- KATA PALING SERING MUNCUL ---")
    if not daftar_ulasan:
        print("[INFO] Belum ada ulasan tersimpan. Silakan input ulasan terlebih dahulu.")
        return

    semua_kata = ambil_semua_kata(daftar_ulasan)
    frekuensi: dict[str, int] = {}

    for kata in semua_kata:
        frekuensi[kata] = frekuensi.get(kata, 0) + 1

    print("Frekuensi seluruh kata:")
    for kata, jumlah in frekuensi.items():
        print(f"  - {kata}: {jumlah}")

    top_3 = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)[:3]
    print("\nTop 3 Kata Terpopuler:")
    for peringkat, (kata, jumlah) in enumerate(top_3, start=1):
        print(f"  {peringkat}. {kata} ({jumlah} kali)")

def cek_keunikan_kata(daftar_ulasan: list[str]) -> None:
    """Fitur 4: Cek Keunikan Kata menggunakan Set."""
    print("\n--- CEK KEUNIKAN KATA ---")
    if not daftar_ulasan:
        print("[INFO] Belum ada ulasan tersimpan. Silakan input ulasan terlebih dahulu.")
        return

    daftar_kata = ambil_semua_kata(daftar_ulasan)
    kata_unik = set(daftar_kata)

    print(f"Total jumlah seluruh kata : {len(daftar_kata)}")
    print(f"Total jumlah kata unik    : {len(kata_unik)}")

def tampilkan_menu() -> None:
    """Menampilkan menu utama CLI."""
    print("\n==========================================")
    print("   NLP TEXT PREPROCESSING & ANALYZER CLI   ")
    print("==========================================")
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")
    print("==========================================")

def main() -> None:
    """Loop utama program CLI."""
    database_ulasan: list[str] = []

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ").strip()

        try:
            menu_dipilih = int(pilihan)
        except ValueError:
            print("[ERROR] Input menu harus berupa angka (1-5).")
            continue

        if menu_dipilih == 1:
            tambah_ulasan(database_ulasan)
        elif menu_dipilih == 2:
            analisis_sentimen(database_ulasan)
        elif menu_dipilih == 3:
            kata_paling_sering(database_ulasan)
        elif menu_dipilih == 4:
            cek_keunikan_kata(database_ulasan)
        elif menu_dipilih == 5:
            print("\nTerima kasih telah menggunakan NLP Text Analyzer CLI. Sampai jumpa!")
            break
        else:
            print("[ERROR] Pilihan tidak valid. Silakan pilih angka 1 sampai 5.")


if __name__ == "__main__":
    main()