# ---------------------------------------------
#  Třída, která převezme všechno od jiné
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Minulá lekce skončila spořicím účtem. Umí všechno, co běžný účet,
# a navíc mu banka připisuje úrok. Napsala jsi ho tak, že jsi celou
# třídu Ucet opsala a přidala jednu metodu. Pravidla pro vklad a výběr
# pak byla na dvou místech.
#
# Tady je běžný účet z minulé lekce, celý:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        return True

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        return True

    def preved(self, komu, castka):
        if not self.vyber(castka):
            return False
        komu.vloz(castka)
        return True


# Spořicí účet teď napíšeš jinak. Za název třídy dáš do závorky třídu,
# od které má všechno převzít, a dovnitř napíšeš jen to, co je nové:
class SporiciUcet(Ucet):
    def pripis_urok(self):
        self.zustatek += self.zustatek * 2 // 100


# To je celé. SporiciUcet nemá vlastní __init__, vloz ani __str__,
# a přesto je umí:
sporeni = SporiciUcet("Anna", 10000)
print(sporeni)              # Účet Anna: 10000 Kč

sporeni.vloz(5000)
sporeni.pripis_urok()
print(sporeni)              # Účet Anna: 15300 Kč

# Tomu se říká dědičnost. SporiciUcet zdědil od třídy Ucet všechny
# metody a k nim přidal jednu svoji.
#
# Pojmy, které uslyšíš:
#
# - Ucet je rodič (taky předek nebo nadtřída),
# - SporiciUcet je potomek (taky podtřída). Dědí od třídy Ucet.


# Pravidla zůstala napsaná jen jednou, ve třídě Ucet. Spořicí účet je
# hlídá úplně stejně:
if not sporeni.vyber(100000):
    print("Na tolik nemáš.")        # Na tolik nemáš.


# Spořicí a běžný účet spolu umí i pracovat. preved čeká, že druhý účet
# má metodu vloz, a spořicí účet ji má:
bezny = Ucet("Anna", 3000)
bezny.preved(sporeni, 1000)
print(bezny)                # Účet Anna: 2000 Kč
print(sporeni)              # Účet Anna: 16300 Kč


# Až budeš chtít pravidlo pro vklad změnit, změníš ho na jednom místě,
# v Ucet, a platí pro oba druhy účtů. Kvůli tomu dědičnost existuje.
