class Hero:
    # pertama kali di panggil (summon)
    # self = dirinya sendiri /internal
    def __init__(self, name, job, hp):
        self.name = name
        self.job = job
        self.hp = hp
        print(f"Hero {self.name} telah di summon!😎")

        def heal(self):
            print(f" {self,name} menium potion....")
            heal_amount = 45
            self.hp += heal_amount
            print(f"❤️ HP {self.name} bertambah +{heal_amount}")

    def take_damege(self, damege):
        # selff.hp = self.hp - damege (aslinya)
        self.hp -= damege
        print(f"🎆 {self.name} terkena {damege} damege\n")
        print(f" 💕sisa hp: {self.hp}")
        if self.hp == 0:
            print(f"🈲 {self.name} tereleminasi dari arena!")

    def attack(self, enemy, damage):
        print(f"⚔️{self.name} menyerang {enemy.name}!")
        # PANGGIL METHOD LAIN DARI DALAM
        enemy.take_damege(damage)

    # fungsi cek status terkini
    def __str__(self):
        status ="🟢hidup"
        if self.hp == 0:
            statusm = "☠️mati"

        return f"[{self.job}] {self.name} | hp {self.hp} | status"

# buat objek / summon hero hero ke lobby
guinivera =Hero("guinivera", "figter", 100)
cecilion =Hero("ceciloion", "mage", 100)
grangger =Hero("grengger", "marksman", 100)
guinivera.attack(cecilion, 58)
cecilion.attack(guinivera, 79)
print('SKILL 3 ANGKAT')
guinivera.attack(cecilion, 52)
# cek status terkini
print(guinivera)
print(cecilion)

