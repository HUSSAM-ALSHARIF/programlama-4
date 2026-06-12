from kullanici import Kullanici
from bilgisayar import Bilgisayar
from strateji import OrtaStrateji
from oyun import Oyun
from veri_okuyucu import VeriOkuyucu

# veri oku
okuyucu = VeriOkuyucu("sporcular.txt")
kartlar = okuyucu.oku()

# oyuncular
user = Kullanici("Husam")
pc = Bilgisayar("CPU", OrtaStrateji())

# kart dağıt
user.kartlar = kartlar[:len(kartlar)//2]
pc.kartlar = kartlar[len(kartlar)//2:]

# oyun
oyun = Oyun(user, pc)
oyun.baslat()