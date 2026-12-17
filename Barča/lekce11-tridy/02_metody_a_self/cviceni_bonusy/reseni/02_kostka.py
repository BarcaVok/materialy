# Řešení bonusu 2 – Metody a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Kostka. Konstruktor dostane počet stěn, výchozí je 6.
#    Metoda hod vrátí náhodné číslo od 1 do počtu stěn. Jak se losuje,
#    víš z lekce 4.
#
#    Pak vytvoř obyčejnou kostku a házej, dokud nepadne šestka. Vypisuj
#    každý hod a nakonec, kolik hodů to trvalo. Nakonec jednou hoď
#    kostkou s dvaceti stěnami.
#
#      Padlo 3.
#      Padlo 1.
#      Padlo 6.
#      Šestka padla na 3. hod.
#      Na dvacetistěnné kostce padlo 17.

from random import randrange


class Kostka:
    def __init__(self, steny=6):
        self.steny = steny

    def hod(self):
        return randrange(1, self.steny + 1)


kostka = Kostka()

pocet = 0
cislo = 0
while cislo != 6:
    cislo = kostka.hod()
    pocet += 1
    print(f"Padlo {cislo}.")

print(f"Šestka padla na {pocet}. hod.")

velka = Kostka(20)
print(f"Na dvacetistěnné kostce padlo {velka.hod()}.")
