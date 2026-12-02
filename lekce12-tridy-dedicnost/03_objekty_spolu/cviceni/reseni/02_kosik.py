# Řešení cvičení 2 – Objekty spolu
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# V minulé lekci držel košík položky jako n-tice (nazev, cena). Teď
# bude každá položka objekt.
#
#    Napiš třídu Polozka:
#    - __init__ dostane název, cenu za kus a počet kusů (výchozí 1),
#    - metoda cena_celkem vrátí cenu krát počet kusů,
#    - __str__ vrátí třeba "mléko: 2 ks po 25 Kč = 50 Kč".
#
#    A třídu Kosik:
#    - košík MÁ položky: __init__ nastaví prázdný seznam,
#    - metoda pridej dostane objekt Polozka a přidá ho do seznamu,
#    - metoda celkem sečte cena_celkem všech položek,
#    - __str__ vrátí každou položku na vlastním řádku a pod nimi součet.
#
#      rohlík: 4 ks po 3 Kč = 12 Kč
#      mléko: 2 ks po 25 Kč = 50 Kč
#      máslo: 1 ks po 60 Kč = 60 Kč
#      Celkem: 122 Kč


class Polozka:
    def __init__(self, nazev, cena, kusu=1):
        self.nazev = nazev
        self.cena = cena
        self.kusu = kusu

    def __str__(self):
        celkem = self.cena_celkem()
        return f"{self.nazev}: {self.kusu} ks po {self.cena} Kč = {celkem} Kč"

    def cena_celkem(self):
        return self.cena * self.kusu


class Kosik:
    def __init__(self):
        self.polozky = []

    def __str__(self):
        radky = []
        for polozka in self.polozky:
            radky.append(str(polozka))
        radky.append(f"Celkem: {self.celkem()} Kč")
        return "\n".join(radky)

    def pridej(self, polozka):
        self.polozky.append(polozka)

    def celkem(self):
        soucet = 0
        for polozka in self.polozky:
            soucet += polozka.cena_celkem()
        return soucet


kosik = Kosik()
kosik.pridej(Polozka("rohlík", 3, 4))
kosik.pridej(Polozka("mléko", 25, 2))
kosik.pridej(Polozka("máslo", 60))
print(kosik)

# Košík neví, jak se počítá cena položky. Jen se každé zeptá
# na cena_celkem(). Kdyby položka uměla množstevní slevu, košík by se
# nezměnil. To si vyzkoušíš v dalším cvičení.
#
# str(polozka) z položky udělá text pomocí jejího __str__, stejně jako
# str(42) z čísla.
