# ---------------------------------------------
#  __str__: jak se objekt vypíše
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek


anna = Ucet("Anna", 1000)

# Co se stane, když objekt vypíšeš?
print(anna)         # <__main__.Ucet object at 0x7f3a2c1b5e50>

# Python neví, co je na účtu důležité. Vypíše aspoň třídu a adresu
# v paměti. Číslo na konci bude u tebe jiné.


# Proto jsi zatím psala metodu vypis. Python má na to ale vlastní
# metodu: __str__. Zavolá ji sám, kdykoli z objektu potřebuje text.
# __str__ text nevypisuje, ale vrací:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"


anna = Ucet("Anna", 1000)

print(anna)                     # Účet Anna: 1000 Kč
print(f"Výpis: {anna}")         # Výpis: Účet Anna: 1000 Kč

text = str(anna)
print(text.upper())             # ÚČET ANNA: 1000 KČ

# print, f-string i str() teď použijí __str__. Je to lepší než vypis:
# text můžeš vypsat, ale taky vložit do věty nebo dál upravit.


# __str__ musí text vrátit. Když místo return napíšeš print:
#
#     def __str__(self):
#         print(f"Účet {self.majitel}: {self.zustatek} Kč")
#
#     print(anna)
#     TypeError: __str__ returned non-string (type NoneType)
#
# Metoda text vypsala, ale vrátila None, a print potřeboval text.
# Platí to, co v lekci 10: funkce vrací, program mluví.
