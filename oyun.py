import random

class Oyun:

    def __init__(self, user, pc):
        self.user = user
        self.pc = pc
        self.turlar = ["futbolcu", "futbolcu", "futbolcu"]

    def baslat(self):

        for i in range(5):
            print("\n--- TUR ---")

            k1 = self.user.kartSec("futbolcu")
            k2 = self.pc.kartSec("futbolcu")

            ozellik = random.choice(["penalti", "serbestVurus", "karsiKarsiya"])
            print("Ozellik:", ozellik)

            p1 = k1.performans(ozellik, self.user.moral)
            p2 = k2.performans(ozellik, self.pc.moral)

            print(k1.isim, "vs", k2.isim)

            if p1 > p2:
                self.user.skor += 10
                print("Kazandin")
            elif p2 > p1:
                self.pc.skor += 10
                print("Kaybettin")
            else:
                print("Berabere")