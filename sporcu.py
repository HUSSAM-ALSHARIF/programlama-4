from abc import ABC, abstractmethod

class Sporcu(ABC):
    def __init__(self, id, isim, takim, enerji, dayaniklilik, yetenek):
        self.id = id
        self.isim = isim
        self.takim = takim
        self.enerji = enerji
        self.dayaniklilik = dayaniklilik
        self.seviye = 1
        self.yetenek = yetenek

    @abstractmethod
    def performans(self, ozellik, moral):
        pass

    def moral_bonus(self, moral):
        if moral > 70:
            return 10
        elif moral > 40:
            return 5
        return -5