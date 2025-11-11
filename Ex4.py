from math import pi

class Cercle:
    def __init__(self, rayon: float):
        self.rayon = rayon

    @property
    def rayon(self):
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        if valeur <= 0:
            raise ValueError("Le rayon doit être positif.")
        self._rayon = valeur

    @property
    def perimetre(self):
        return 2 * pi * self._rayon

    @property
    def surface(self):
        return pi * self._rayon ** 2

    def agrandir(self, pourcentage: float):
        self._rayon *= 1 + (pourcentage / 100)


c = Cercle(3)
print(c.perimetre)
print(c.surface)

try:
    c.rayon = -5
except ValueError as e:
    print("Erreur capturée :", e)
