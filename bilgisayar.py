from oyuncu import Oyuncu

class Bilgisayar(Oyuncu):
    def __init__(self, isim, strateji):
        super().__init__(isim)
        self.strateji = strateji

    def kartSec(self, brans):
        uygun = [k for k in self.kartlar if brans in k.__class__.__name__.lower()]
        return self.strateji.sec(uygun)