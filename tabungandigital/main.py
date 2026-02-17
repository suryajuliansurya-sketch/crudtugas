# TABUNGAN DIGITAL SANTRI SMA HSI BOARDING SHCOOL PURWOREJO
# TENTANG PER UANGAN SANTRI
from tabungan import TabunganSantri
from data_santri import DATA_SANTRI

def main():
    santri_list = {}
    
    # Auto-load data santri
    print("📂 Memuat data santri...")
    for nama, nis, saldo in DATA_SANTRI:
        santri_list[nis] = TabunganSantri(nama, nis, saldo)
    print("✅ 6 santri siap digunakan!\n")

    while True:
        print("=== TABUNGAN DIGITAL SANTRI ===")
        print("1. Buka Rekening Baru")
        print("2. Setor Tunai")
        print("3. Tarik Tunai") 
        print("4. Cek Saldo")
        print("5. Lihat Mutasi")
        print("0. Keluar")
        
        pilihan = input("\nPilih (0-5): ").strip()
        
        if pilihan == "1":
            nama = input("Nama: ")
            nis = input("NIS: ")
            saldo = float(input("Saldo awal (0): ") or 0)
            santri_list[nis] = TabunganSantri(nama, nis, saldo)
            print("✅ Rekening baru dibuat!")
            
        elif pilihan in ["2", "3", "4"]:
            nis = input("NIS: ")
            if nis in santri_list:
                santri = santri_list[nis]
                print("\n--- INFO ---")
                santri.cek_saldo()
                
                if pilihan == "2":
                    jumlah = float(input("Setor: "))
                    santri.setor_tunai(jumlah)
                elif pilihan == "3":
                    jumlah = float(input("Tarik: "))
                    santri.tarik_tunai(jumlah)
                else:
                    pass
            else:
                print("❌ NIS tidak ditemukan!")
                
        elif pilihan == "5":
            try:
                with open("mutasi.txt", "r") as f:
                    print("\n📋 MUTASI TERAKHIR:")
                    print(f.read())
            except FileNotFoundError:
                print("Belum ada transaksi.")
                
        elif pilihan == "0":
            print("👋 Terima kasih!")
            break

if __name__ == "__main__":
    main()
