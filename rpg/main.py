from monster import Monster
from mage import Mage
from warrior import Warrior

aldos = Warrior("Fredrin", 100)
nana = Mage("Lylia", 100)
dragon = Monster("Dragon King", 1000)

#update attr hp
#nana.set_hp(50)
#aldos.set_hp(100)
# ambil attr
print(f"HP Nana.get_")
print(aldos)
print(nana)
print(dragon)

nana.heal()
nana.cast_spell()
nana.ultimate(dragon)
aldos.ultimate(dragon)
print(dragon)

print("=== RAID PARTY DI MULAI! ===\n")
print("=" * 30)
running = True
while running:
    print(dragon)
    print("=== PILIHAN AKSI: ")
    print("*** 1.attack")
    print("*** 2.Heal")
    print("*** 3.ultimate")
    print("*** 4.exit")

    aksi = int(input("Masukan aksi : "))

    if aksi == 4:
        running = False
        