# python adalah bahasa pemoggraman yang mudah di mengerti
# Program CRUD sederhana {Data Hero MLBB}

data_skin = [
    {"id": 1, "hero": "Khufra", "skin": "Volcanic Overlord", "harga": 899},
    {"id": 2, "hero": "Yu Zhong", "skin": "Exorcist", "harga": 4000},
    {"id": 3, "hero": "Ling", "skin": "Serene Plume", "harga": 899},
    {"id": 4, "hero": "Cecilion", "skin": "Soul Vessel", "harga": 4500},
    {"id": 5, "hero": "Beatrix", "skin": "Light Chaser", "harga": 899}
]

def tambah_skin():
    print("\n=== Tambah Data Skin ===")
    id_data = int(input("Masukkan ID: "))
    hero = input("Nama Hero: ")
    skin = input("Nama Skin: ")
    harga = int(input("Harga Skin (Diamond): "))

    data_skin.append({
        "id": id_data,
        "hero": hero,
        "skin": skin,
        "harga": harga
    })
    print("✅ Skin berhasil ditambahkan!")

def tampil_skin():
    print("\n=== Daftar Skin MLBB ===")
    if len(data_skin) == 0:
        print("⚠️ Data kosong")
    else:
        for d in data_skin:
            print(f"ID:{d['id']} | Hero:{d['hero']} | Skin:{d['skin']} | Harga:{d['harga']} DM")

def ubah_skin():
    print("\n=== Ubah Data Skin ===")
    id_cari = int(input("Masukkan ID Skin: "))

    for d in data_skin:
        if d["id"] == id_cari:
            d["hero"] = input("Hero baru: ")
            d["skin"] = input("Skin baru: ")
            d["harga"] = int(input("Harga baru: "))
            print("✅ Data skin berhasil diubah!")
            return

    print("❌ Skin tidak ditemukan")

def hapus_skin():
    print("\n=== Hapus Data Skin ===")
    id_cari = int(input("Masukkan ID Skin: "))

    for d in data_skin:
        if d["id"] == id_cari:
            data_skin.remove(d)
            print("✅ Data skin berhasil dihapus!")
            return

    print("❌ Skin tidak ditemukan")

# Program Utama
while True:
    print("\n=== MENU SKIN MLBB ===")
    print("1. Tambah skin")
    print("2. Tampilkan skin")
    print("3. Ubah skin")
    print("4. Hapus skin")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_skin()
    elif pilihan == "2":
        tampil_skin()
    elif pilihan == "3":
        ubah_skin()
    elif pilihan == "4":
        hapus_skin()
    elif pilihan == "0":
        print("👋 Keluar dari program")
        break
    else:
        print("⚠️ Pilihan tidak valid")
