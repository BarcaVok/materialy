# Řešení cvičení 2 – Metody a self
# Opravený program. Pod ním jsou všechny tři chyby popořadě.

class Kniha:
    def __init__(self, nazev, autor, stran):
        self.nazev = nazev
        self.autor = autor
        self.stran = stran

    def vypis(self):
        print(f"{self.nazev} ({self.autor}), {self.stran} stran")

    def vypis_delku(self):
        if self.stran < 250:
            print(f"{self.nazev} je krátká kniha.")
        else:
            print(f"{self.nazev} je dlouhá kniha.")


saturnin = Kniha("Saturnin", "Zdeněk Jirotka", 200)
saturnin.vypis()
saturnin.vypis_delku()

babicka = Kniha("Babička", "Božena Němcová", 300)
babicka.vypis()
babicka.vypis_delku()


# 1. Metoda vypis neměla self:
#
#        TypeError: Kniha.vypis() takes 0 positional arguments but 1 was given
#
#    Python předal objekt saturnin za self a metoda pro něj neměla místo.
#
# 2. Překlep v názvu metody, vypis_delka místo vypis_delku:
#
#        AttributeError: 'Kniha' object has no attribute 'vypis_delka'
#
#    Hláška je stejná jako u překlepu v atributu: objekt nic takového
#    nemá.
#
# 3. stran bez self.:
#
#        NameError: name 'stran' is not defined
#
#    Samotné stran je obyčejná proměnná a ta v metodě není. Počet stran
#    je uložený v objektu, v self.stran.
