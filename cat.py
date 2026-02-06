# class (kerangka) namaclass:
class cat:
    #_init_ = construktor
    #fungsi yang pertama kali di panggil 
    #self = key khusus yang magakses internal class
    def __init__(self, color, height ):
        #set attribute2 yang ada ke self
        self.color = color 
        self.height = height
        
# buat objek (turunan dari kelas)
garfield = cat("orangge", 10)
persia = cat("white", 7)
#cek objek dari kelas kucing 
print("obj garfield:", garfield)
print("obj persia:", persia)
# akses atribute dari objek
print(f"garfield berwarna {garfield.color}")
print(f"garfield tinggi {garfield.height} cm")