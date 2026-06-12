from futbolcu import Futbolcu

class VeriOkuyucu:

    def __init__(self, dosya):
        self.dosya = dosya

    def oku(self):
        kartlar = []

        with open(self.dosya, "r", encoding="utf-8") as f:
            for s in f:
                v = s.strip().split(",")

                if v[0] == "futbolcu":
                    kart = Futbolcu(
                        v[1], v[2], v[3],
                        int(v[4]), int(v[5]), v[6],
                        int(v[7]), int(v[8]), int(v[9])
                    )
                    kartlar.append(kart)

        return kartlar