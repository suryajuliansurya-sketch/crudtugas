class TabunganSantri:
    def __init__(self, nama, nis, saldo_awal=0):
        self.nama = nama
        self.nis = nis
        self.__saldo = saldo_awal  # Private saldo

    def setor_tunai(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah
            self._log_mutasi(f"SETOR +{jumlah}")
            print(f"✅ Setor {jumlah:,} berhasil. Saldo: {self.__saldo:,}")
        else:
            print("❌ Jumlah setor harus positif!")

    def tarik_tunai(self, jumlah):
        if jumlah > 0 and jumlah <= self.__saldo:
            self.__saldo -= jumlah
            self._log_mutasi(f"TARIK -{jumlah}")
            print(f"✅ Tarik {jumlah:,} berhasil. Saldo: {self.__saldo:,}")
        else:
            print("❌ Gagal: Saldo tidak cukup!")

    def cek_saldo(self):
        print(f"👤 {self.nama} | NIS: {self.nis} | 💰 {self.__saldo:,}")

    def _log_mutasi(self, transaksi):  # Private method untuk log
        with open("mutasi.txt", "a") as f:
            f.write(f"{self.nis} | {transaksi} | {self.__saldo:,}\n")
