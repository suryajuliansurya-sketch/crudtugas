class Hero:
    def __init__(self, name, role, hp, hero_type="hero"):
        self.name = name
        self.role = role
        self.type = hero_type      # hero / normal / boss
        self.max_hp = hp
        self.hp = hp
        self.rage = False
        print(f"✨ {self.name} [{self.role}] muncul! HP: {self.hp}")

    def is_alive(self):
        return self.hp > 0

    def attack(self, enemy, damage):
        if not self.is_alive():
            print(f"💀 {self.name} mati dan tidak bisa menyerang!")
            return

        if damage <= 0:
            print("⚠️ Damage tidak valid!")
            return

        # RAGE MODE LORD
        if self.type == "boss" and self.hp <= self.max_hp / 2:
            if not self.rage:
                self.rage = True
                print("🔥 LORD MEMASUKI RAGE MODE!")
            damage *= 2
            print("💥 CRITICAL HIT!")

        print(f"⚔️ {self.name} menyerang {enemy.name} ({damage} DMG)")
        enemy.take_damage(damage)

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

        print(f"🩸 {self.name} HP tersisa: {self.hp}")

        if self.hp == 0:
            print(f"☠️ {self.name} telah gugur!")

    def heal(self):
        if not self.is_alive():
            print(f"💀 {self.name} mati dan tidak bisa heal!")
            return

        if self.role == "Tank":
            heal = 20
        elif self.role == "Fighter":
            heal = 25
        elif self.role == "Assassin":
            heal = 15
        elif self.role == "Mage":
            heal = 18
        elif self.role == "Support":
            heal = 40
        else:
            heal = 20

        self.hp += heal
        if self.hp > self.max_hp:
            self.hp = self.max_hp

        print(f"💚 💊 {self.name} heal +{heal} HP (HP: {self.hp})")


# ======================
# HERO META MLBB
# ======================
print("\n=== HERO META MLBB ===")
tank = Hero("claude", "makrsman", 125)
fighter = Hero("Arlott", "Fighter", 150)
assassin = Hero("Ling", "Assassin", 110)
mage = Hero("Valentina", "Mage", 120)
support = Hero("Estes", "Support", 140)

# ======================
# MUSUH
# ======================
print("\n=== MINION ===")
minion = Hero("Minion", "Monster", 70, "normal")

print("\n=== LORD ===")
lord = Hero("Lord", "Boss", 2600, "boss")

# ======================
# SIMULASI CERITA
# ======================
print("\n=== EARLY GAME ===")
tank.attack(minion, 45)
mage.attack(minion, 40)
assassin.attack(minion, 50)   # Minion mati

print("\n=== TEAMFIGHT LAWAN LORD ===")
fighter.attack(lord, 450)
mage.attack(lord, 560)
lord.attack(tank, 59)

assassin.attack(lord, 328)     # LORD MASUK RAGE MODE
lord.attack(assassin, 40)     # CRITICAL HIT

support.heal()
tank.attack(lord, 90)
