# Cvičení 2 – Metody a self
# Oprav kód a soubor spusť (Run).

# Program s třídou Kniha má tři chyby. Spusť ho, přečti hlášku,
#    oprav první chybu a spusť znovu. Tak dál, dokud nevypíše:
#
#      Saturnin (Zdeněk Jirotka), 200 stran
#      Saturnin je krátká kniha.
#      Babička (Božena Němcová), 300 stran
#      Babička je dlouhá kniha.

class Kniha:
    def __init__(self, nazev, autor, stran):
        self.nazev = nazev
        self.autor = autor
        self.stran = stran

    def vypis():
        print(f"{self.nazev} ({self.autor}), {self.stran} stran")

    def vypis_delku(self):
        if stran < 250:
            print(f"{self.nazev} je krátká kniha.")
        else:
            print(f"{self.nazev} je dlouhá kniha.")


saturnin = Kniha("Saturnin", "Zdeněk Jirotka", 200)
saturnin.vypis()
saturnin.vypis_delka()

babicka = Kniha("Babička", "Božena Němcová", 300)
babicka.vypis()
babicka.vypis_delku()
