from sporcu import Sporcu

class Futbolcu(Sporcu):
    def __init__(self, id, isim, takim, enerji, dayaniklilik, yetenek,
                 penalti, serbest, karsi):
        super().__init__(id, isim, takim, enerji, dayaniklilik, yetenek)

        self.penalti = penalti
        self.serbestVurus = serbest
        self.karsiKarsiya = karsi

    def performans(self, ozellik, moral):
        val = getattr(self, ozellik)

        if self.enerji < 40:
            val *= 0.8
        elif self.enerji < 70:
            val *= 0.9

        return val + self.moral_bonus(moral) + (self.seviye * 3)