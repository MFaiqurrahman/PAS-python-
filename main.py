import os
import dbManager
import logika
from datetime import datetime

def sapu():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilRYT(daftar):
    for i, item in enumerate(daftar, start = 1):
        print(f"{i}. {item['tanggal']} -> {item['jam']} jam")

daftar = dbManager.muatData()
while True:

    tingkat, totalJam, totalDay, rata2, saran = logika.cek(daftar)
    sapu()
    print("================================")
    print("   Monitor screen-time harian   ")
    print("================================")
    print(f"KONDISI SAAT INI :   {tingkat} ")
    print(f"TOTAL  AKUMULASI :   {totalJam: .1f} jam dari {len(daftar)} hari ")
    print(f"RATA-RATA        :   {rata2: .1f} jam/hari")
    print(f"SARAN SISTEM     :   {saran}")
    print("================================")
    print("1. Input Update harian baru")
    print("2. Cek riwayat")
    print("3. Update jam (jika salah input)")
    print("4. Hapus baris hari tertentu")
    print("0. Keluar")

    pilih = input("pilih menu: ").strip()

 
    if pilih == "0" :
        sapu()
        print("TERIMA KASIH TELAH MENGGUNAKAN APLIKASI INI")
        break

    elif pilih == "1" :
        sapu()
        try:
            print("================================")
            print("    Input durasi harian baru    ")
            print("================================")
            tanggal = input("tanggal-bulan-tahun : ").strip()
            datetime.strptime(tanggal, "%d-%m-%Y")  # Validasi format tanggal

            jam = float(input("Total durasi screen time hari ini (jam) : "))
            if jam <= 0 or jam > 24:
                sapu()
                print("ERROR: Durasi harus lebih dari 0 dan tidak boleh lebih dari 24 jam.")
                input("Tekan Enter untuk melanjutkan...")
 
            else:
                logika.Iharian(daftar, tanggal, jam)
                dbManager.simpanData(daftar)
                tingkatB, _, _, rata2B, _ = logika.cek(daftar)
                sapu()
                print("Data tersimpan!")
                print(f"Kondisimu sekarang : {tingkatB}")
                input("Tekan Enter untuk melanjutkan...")
        except ValueError:
            sapu()
            print("ERROR: WAJIB DIISI DAN FORMAT HARUS SESUAI")
            input("Tekan Enter untuk melanjutkan...")

    elif pilih == "2" :
        sapu()
        print("================================")
        print("         Riwayat harian         ")
        print("================================")

        if not daftar:
            print("BELUM ADA DATA")
        else:
            tampilRYT(daftar)
        
        input("Tekan Enter untuk melanjutkan...")

    elif pilih == "3" :
        sapu()
        print("================================")
        print("      Revisi durasi harian      ")
        print("================================")

        if not daftar:
            print("BELUM ADA DATA")
            input("Tekan Enter untuk melanjutkan...")
            
        else:
            tampilRYT(daftar)
        
        try:
            nomor = int(input("Pilih nomor hari yang ingin diupdate : "))
            if 1 <= nomor <= len(daftar):
                jamNEW = float(input(f"Masukan durasi screen time baru untuk {daftar[nomor - 1]['tanggal']} (jam) : "))
                if jamNEW <= 0 or jamNEW > 24:
                    sapu()
                    print("ERROR: Durasi harus lebih dari 0 dan tidak boleh lebih dari 24 jam.")
                    input("Tekan Enter untuk melanjutkan...")
                else:
                    logika.Uharian(daftar, nomor, jamNEW)
                    dbManager.simpanData(daftar)
                    sapu()
                    print("Data berhasil diupdate!")
                    input("Tekan Enter untuk melanjutkan...")
            else:
                sapu()
                print("ERROR: Nomor yang dipilih tidak valid.")
                input("Tekan Enter untuk melanjutkan...")
        except ValueError:
            sapu()
            print("ERROR: Input harus berupa angka.")
            input("Tekan Enter untuk melanjutkan...")


    elif pilih == "4" :
        sapu()
        print("================================")
        print("      Hapus durasi harian       ")
        print("================================")

        if not daftar:
            print("BELUM ADA DATA")
            input("Tekan Enter untuk melanjutkan...")
            
        else:
            tampilRYT(daftar)
        
        try:
            nomor = int(input("Pilih nomor hari yang ingin dihapus : "))
            if logika.hapus(daftar, nomor):
                dbManager.simpanData(daftar)
                sapu()
                print("Data berhasil dihapus!")
                input("Tekan Enter untuk melanjutkan...")
            else:
                sapu()
                print("ERROR: Nomor yang dipilih tidak valid.")
                input("Tekan Enter untuk melanjutkan...")
        except ValueError:
            sapu()
            print("ERROR: Input harus berupa angka.")
            input("Tekan Enter untuk melanjutkan...")

    else:
        sapu()
        print("ERROR: Pilihan tidak valid. Silahkan pilih menu yang tersedia.")
        input("Tekan Enter untuk melanjutkan...")