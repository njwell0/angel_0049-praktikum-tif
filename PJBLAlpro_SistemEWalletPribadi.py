#1. INISIALISASI STRUKTUR DATA (DICTIONARY)
# Dictionary utama untuk menyimpan seluruh state keuangan

data_keuangan = {
    "saldo": 0.0,
    "daftar_transaksi": [],  # List dictionary untuk riwayat transaksi
    "anggaran": {}           # Dictionary untuk mapping: {kategori: batas_nominal}
}


# 2. FUNGSI-FUNGSI SISTEM (FUNCTIONS)

#fungsi mencatat pemasukan (opsi 1)
def catat_pemasukan(data, kategori, nominal, tanggal, catatan):
    """Mencatat pemasukan uang dan menambah saldo."""
    # percabangan if-elif-else untuk validasi input
    if nominal <= 0:
        print("[GAGAL] Nominal pemasukan harus lebih besar dari Rp 0!") #kalo nominalnya kurang dari atau sama dengan 0
        return False
    elif not kategori.strip():
        print("[GAGAL] Kategori tidak boleh kosong!") #kalo ga diisi
        return False
    else:
        data["saldo"] += nominal # update saldo pada dictionary

        # buat dict transaksi baru
        transaksi_baru = {
            "id": len(data["daftar_transaksi"]) + 1, 
            "jenis": "PEMASUKAN",
            "kategori": kategori.strip(),
            "nominal": nominal,
            "tanggal": tanggal,
            "catatan": catatan
        }

        data["daftar_transaksi"].append(transaksi_baru) # simpan ke dalam list transaksi
        print(f"[SUKSES] Pemasukan sebesar Rp {nominal:,.2f} berhasil dicatat.")
        return True

#fungsi mencatat pengeluaran (opsi 2)
def catat_pengeluaran(data, kategori, nominal, tanggal, catatan):
    """Mencatat pengeluaran, mengurangi saldo, dan memicu evaluasi anggaran."""
    # percabangan if-elif-else untuk aturan saldo dan validasi nominal
    if nominal <= 0:
        print("[GAGAL] Nominal pengeluaran harus lebih besar dari Rp 0!") #kalo nominal dibawah atau sama dengan 0
        return False
    elif nominal > data["saldo"]:
        print(f"[GAGAL] Saldo tidak mencukupi! Saldo saat ini: Rp {data['saldo']:,.2f}") #kalo saldo ga cukup
        return False
    else:
        data["saldo"] -= nominal # kurangi saldo

        # buat dict transaksi baru
        transaksi_baru = {
            "id": len(data["daftar_transaksi"]) + 1,
            "jenis": "PENGELUARAN",
            "kategori": kategori.strip(),
            "nominal": nominal,
            "tanggal": tanggal,
            "catatan": catatan
        }

        # Simpan ke list
        data["daftar_transaksi"].append(transaksi_baru)
        print(f"[SUKSES] Pengeluaran dicatat. Sisa saldo saat ini: Rp {data['saldo']:,.2f}")

        evaluasi_anggaran(data, kategori.strip()) # panggil fungsi evaluasi batas anggaran
        return True


#fungsi mengatur batas anggaran suatu kategori (opsi 3)
def atur_anggaran(data, kategori, batas_nominal):
    """Menetapkan batas pengeluaran untuk kategori tertentu."""
    if batas_nominal <= 0:
        print("[GAGAL] Batas nominal anggaran harus lebih dari Rp 0!") #kalo batasnya dibawah atau sama dengan 0
    elif not kategori.strip():
        print("[GAGAL] Nama kategori tidak boleh kosong!") #kalo ga diisi
    else:
        data["anggaran"][kategori.strip()] = batas_nominal # Simpan batas anggaran ke dalam dictionary
        print(f"[SUKSES] Anggaran kategori '{kategori.strip()}' ditetapkan: Rp {batas_nominal:,.2f}") #kalo inputnya valid


#fungsi cek batas anggaran
def evaluasi_anggaran(data, kategori):
    """Mengevaluasi pemakaian anggaran kategori dengan aturan if-elif-else."""
    # Cek apakah kategori ada di dictionary anggaran
    if kategori not in data["anggaran"]:
        return
    batas = data["anggaran"][kategori] 
    total_terpakai = 0.0

    # perulangan for untuk menjumlahkan pengeluaran pada kategori tertentu
    for trx in data["daftar_transaksi"]:
        if trx["jenis"] == "PENGELUARAN" and trx["kategori"].lower() == kategori.lower():
            total_terpakai += trx["nominal"]

    persentase = (total_terpakai / batas) * 100

    # percabangan if-elif-else untuk aturan batas peringatan anggaran
    if persentase > 100:
        print(f"\n>> [PERINGATAN BAHAYA] Pengeluaran '{kategori}' MELEBIHI ANGGARAN!") #peringatan kalo melebihi batas anggaran
        print(f">> Terpakai: Rp {total_terpakai:,.2f} dari Rp {batas:,.2f} ({persentase:.1f}%)\n")
    elif persentase >= 80:
        print(f"\n>> [PERINGATAN WASPADA] Pengeluaran '{kategori}' mendekati batas!") #peringatan klo mendekati batas anggaran
        print(f">> Terpakai: Rp {total_terpakai:,.2f} dari Rp {batas:,.2f} ({persentase:.1f}%)\n")
    else:
        print(f">> [INFO] Anggaran '{kategori}' aman. Terpakai: {persentase:.1f}%\n") #sesuai anggaran


#fungsi menampilkan tingkasan keuangan (opsi 4)
def tampilkan_ringkasan(data, nama):
    """Menghitung dan menampilkan total pemasukan, pengeluaran, dan net cash flow."""
    total_masuk = 0.0
    total_keluar = 0.0

    # Perulangan for untuk data dari list transaksi
    for trx in data["daftar_transaksi"]:
        if trx["jenis"] == "PEMASUKAN":
            total_masuk += trx["nominal"]
        elif trx["jenis"] == "PENGELUARAN":
            total_keluar += trx["nominal"]

    cash_flow = total_masuk - total_keluar

    print("\n" + "=" * 45)
    print("             RINGKASAN KEUANGAN              ")
    print("=" * 45)
    print(f" Nama Pengguna          : {nama}")
    print(f" Saldo Saat Ini          : Rp {data['saldo']:>15,.2f}")
    print(f" Total Seluruh Pemasukan : Rp {total_masuk:>15,.2f}")
    print(f" Total Pengeluaran       : Rp {total_keluar:>15,.2f}")
    print("-" * 45)
    print(f" Cash Flow Bersih        : Rp {cash_flow:>15,.2f}")
    print("=" * 45)

    print("\nRINCIAN TRANSAKSI")
    print("-" * 80)
    print(f"{'Tanggal':<14} {'Jenis':<13} {'Kategori':<16} {'Nominal (Rp)':>18}")
    print("-" * 80)
    if not data["daftar_transaksi"]:
        print("Belum ada transaksi yang tercatat.") #kalo
    else:
        for trx in data["daftar_transaksi"]:
            print(f"{trx.get('tanggal', '-'):<14} {trx['jenis']:<13} "
                  f"{trx['kategori']:<16} {trx['nominal']:>18,.2f}")
    print("-" * 80)


#fungsi menampilkan riwayat transaksi (opsi 5)
def tampilkan_riwayat(data, nama):
    """Menampilkan seluruh isi list transaksi."""
    print("\n" + "=" * 88)
    print("                              RIWAYAT TRANSAKSI                               ")
    print("=" * 88)
    print(f" Nama Pengguna: {nama}")

    if not data["daftar_transaksi"]:
        print(" [Belum ada transaksi yang tercatat]")
    else:
        print(f"{'ID':<5} {'Tanggal':<14} {'Jenis':<13} {'Kategori':<16} {'Nominal (Rp)':>18}  Catatan")
        print("-" * 88)
        for trx in data["daftar_transaksi"]:
            print(f"{trx['id']:<5} {trx.get('tanggal', '-'):<14} {trx['jenis']:<13} "
                  f"{trx['kategori']:<16} {trx['nominal']:>18,.2f}  {trx['catatan']}")
    print("=" * 88)



# 3. MENU UTAMA MENGGUNAKAN WHILE LOOP & PERCABANGAN


def main():
    nama = input("Masukkan nama Anda: ").strip()
    print(f"\nHalo, {nama}! Selamat datang di sistem manajemen keuangan pribadi.")

    program_berjalan = True

    # Perulangan WHILE agar program terus berjalan sampai pengguna keluar
    while program_berjalan:
        print("\n=== SISTEM MANAJEMEN KEUANGAN PRIBADI ===")
        print("1. Catat Pemasukan")
        print("2. Catat Pengeluaran")
        print("3. Atur Batas Anggaran")
        print("4. Tampilkan Ringkasan Finansial")
        print("5. Tampilkan Riwayat Transaksi")
        print("6. Keluar Program")
        
        pilihan = input("Pilih menu (1-6): ").strip()

        # Percabangan IF-ELIF-ELSE untuk navigasi menu
        if pilihan == "1": 
            try:
                kategori = input("Masukkan Kategori (misal: Gaji, Bonus): ")
                nominal = float(input("Masukkan Nominal (Rp): "))
                tanggal = input("Masukkan tanggal (yyyy/mm/dd): ").strip()
                catatan = input("Catatan tambahan: ")
                catat_pemasukan(data_keuangan, kategori, nominal, tanggal, catatan) #kalau diisi semua dgn benar
            except ValueError:
                print("[ERROR] Masukkan angka yang valid untuk nominal!") #kalau nominalnya invalid

        elif pilihan == "2":
            try:
                kategori = input("Masukkan Kategori (misal: Makan, Transport): ")
                nominal = float(input("Masukkan Nominal (Rp): "))
                tanggal = input("Masukkan tanggal (yyyy/mm/dd): ").strip()
                catatan = input("Catatan tambahan: ")
                catat_pengeluaran(data_keuangan, kategori, nominal, tanggal, catatan) #kalo inputnya valid
            except ValueError:
                print("[ERROR] Masukkan angka yang valid untuk nominal!") #kalo nominalnya ga valid

        elif pilihan == "3":
            try:
                kategori = input("Masukkan Kategori yang ingin dibatasi: ")
                batas = float(input("Masukkan Batas Nominal Anggaran (Rp): "))
                atur_anggaran(data_keuangan, kategori, batas)
            except ValueError:
                print("[ERROR] Masukkan angka yang valid untuk nominal!")

        elif pilihan == "4":
            tampilkan_ringkasan(data_keuangan, nama)

        elif pilihan == "5":
            tampilkan_riwayat(data_keuangan, nama)

        elif pilihan == "6":
            print("\nTerima kasih telah menggunakan sistem manajemen keuangan. Sampai jumpa!")
            program_berjalan = False  # Menghentikan perulangan while

        else:
            print("[ERROR] Pilihan menu tidak valid! Silakan masukkan opsi 1 hingga 6.")

main()