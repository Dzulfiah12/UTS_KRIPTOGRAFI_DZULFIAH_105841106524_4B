import hashlib
import sys
import os

def hitung_hash(teks_input):
    """Fungsi untuk menghitung hash MD5 dan SHA-256 dari string input."""
    data_bytes = teks_input.encode('utf-8')
    md5_hash = hashlib.md5(data_bytes).hexdigest()
    sha256_hash = hashlib.sha256(data_bytes).hexdigest()
    return md5_hash, sha256_hash

def cetak_garis():
    print("=" * 65)

def main():
    # Bersihkan layar terminal (opsional, biar rapi saat pertama kali run)
    os.system('cls' if os.name == 'nt' else 'clear')
    
    cetak_garis()
    print("      SISTEM VERIFIKASI INTEGRITAS FILE (MD5 & SHA-256)      ")
    print("              TUGAS UTS - KRIPTOGRAFI                        ")
    cetak_garis()
    
    # 1. Input Manual untuk File Acuan Asli
    print("\n[LANGKAH 1: INPUT DATA ASLI SEBAGAI ACUAN]")
    while True:
        file_asli_content = input("Masukkan isi teks/data File Asli: ").strip()
        if file_asli_content:
            break
        print("❌ Input tidak boleh kosong! Silakan masukkan teks acuan.")
        
    md5_asli, sha256_asli = hitung_hash(file_asli_content)
    
    print("\n🔹 HASH ACUAN ASLI BERHASIL DISIMPAN:")
    print(f"   -> MD5    : {md5_asli}")
    print(f"   -> SHA-256: {sha256_asli}")
    
    # 2. Masuk ke Perulangan Pengujian Kontinu
    sesi = 1
    while True:
        print(f"\n\n>>> PENGUJIAN SESI #{sesi} <<<")
        print("Silakan masukkan teks uji (atau ketik 'keluar' untuk menyudahi program)")
        file_uji_content = input("Masukkan isi teks/data File Uji: ").strip()
        
        # Fitur keluar program yang aman
        if file_uji_content.lower() == 'keluar':
            print("\n")
            cetak_garis()
            print("  Program Selesai Ditutup. Terima kasih & Semoga UTS Anda Sukses!  ")
            cetak_garis()
            sys.exit()
            
        # Validasi jika user tidak mengetik apa-apa langsung enter
        if not file_uji_content:
            print("❌ Input kosong diabaikan. Silakan masukkan teks atau ketik 'keluar'.")
            continue
            
        md5_uji, sha256_uji = hitung_hash(file_uji_content)
        
        print("\n🔹 HASH DATA UJI GENERATED:")
        print(f"   -> MD5    : {md5_uji}")
        print(f"   -> SHA-256: {sha256_uji}")
        
        # 3. Analisis Komparasi Integritas
        print("\n[HASIL ANALISIS INTEGRITAS DATA]")
        cetak_garis()
        
        if md5_asli == md5_uji and sha256_asli == sha256_uji:
            print(" STATUS    : 🟢 FILE AMAN & VALID (INTEGRITAS 100% TERJAGA)")
            print(" KETERANGAN: Data pembanding cocok persis tanpa ada manipulasi.")
        else:
            print(" STATUS    : 🔴 FILE CORRUPT / SUDAH DIMODIFIKASI!")
            print(" KETERANGAN: Peringatan! Nilai hash tidak sinkron dengan data asli.")
            print("\n DETAIL KERUSAKAN DATA:")
            if md5_asli != md5_uji:
                print(f"  [-] Integritas MD5    : GAGAL (Mismatch)")
            if sha256_asli != sha256_uji:
                print(f"  [-] Integritas SHA-256: GAGAL (Mismatch)")
                
        cetak_garis()
        sesi += 1

if __name__ == "__main__":
    main()