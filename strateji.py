import random

class KolayStrateji:
    def sec(self, kartlar):
        return random.choice(kartlar)


class OrtaStrateji:
    def sec(self, kartlar):

        best = kartlar[0]
        best_score = 0

        for k in kartlar:
            score = k.enerji + k.dayaniklilik + k.seviye * 10

            if score > best_score:
                best_score = score
                best = k

        return best