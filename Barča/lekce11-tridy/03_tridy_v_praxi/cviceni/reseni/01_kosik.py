# Řešení cvičení 1 – Třídy v praxi
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Kosik pro nákupní košík v e-shopu:
#    - nový košík je prázdný: __init__ nastaví atribut polozky na
#      prázdný seznam,
#    - metoda pridej dostane název a cenu a přidá do seznamu n-tici
#      (nazev, cena),
#    - metoda celkem vrátí součet cen,
#    - __str__ vrátí každou položku na vlastním řádku a pod nimi součet.
#      U prázdného košíku vrátí "Košík je prázdný."
#
#    Řádky si skládej do seznamu a nakonec je spoj metodou join z lekce 8
#    se znakem nového řádku: "\n".join(radky).
#
#    Vypiš prázdný košík, pak do něj přidej tři věci a vypiš ho znovu:
#
#      Košík je prázdný.
#      rohlík: 3 Kč
#      mléko: 25 Kč
#      máslo: 60 Kč
#      Celkem: 88 Kč


class Kosik:
    def __init__(self):
        self.polozky = []

    def pridej(self, nazev, cena):
        self.polozky.append((nazev, cena))

    def celkem(self):
        soucet = 0
        for nazev, cena in self.polozky:
            soucet += cena
        return soucet

    def __str__(self):
        if len(self.polozky) == 0:
            return "Košík je prázdný."

        radky = []
        for nazev, cena in self.polozky:
            radky.append(f"{nazev}: {cena} Kč")
        # __str__ volá jinou metodu téhož košíku, proto self.celkem().
        radky.append(f"Celkem: {self.celkem()} Kč")
        return "\n".join(radky)


# Každý košík má vlastní seznam položek, protože __init__ vytvoří nový
# prázdný seznam pro každý nový košík.
kosik = Kosik()
print(kosik)

kosik.pridej("rohlík", 3)
kosik.pridej("mléko", 25)
kosik.pridej("máslo", 60)
print(kosik)
