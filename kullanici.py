from oyuncu import Oyuncu

class Kullanici(Oyuncu):

    def kartSec(self, brans):
        uygun = [k for k in self.kartlar if brans in k.__class__.__name__.lower()]

        for i, k in enumerate(uygun):
            print(i, k.isim)

        sec = int(input("kart sec: "))
        return uygun[sec]