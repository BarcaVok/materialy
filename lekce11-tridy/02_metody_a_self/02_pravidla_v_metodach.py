# ---------------------------------------------
#  Pravidla v metodách
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Vraťme se k pravidlům účtu z první složky: vložit nebo vybrat jde jen
# kladnou částku a vybrat jde jen tolik, kolik na účtu je. Teď je
# hlídají metody. Stejně jako funkce ve slovníkové verzi nic nevypisují,
# jen vrátí True nebo False:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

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


anna = Ucet("Anna", 1000)

if not anna.vyber(5000):
    print("Na účtu není dost peněz.")       # Na účtu není dost peněz.
if not anna.vloz(-200):
    print("Vložit jde jen kladnou částku.") # Vložit jde jen kladnou částku.
anna.vyber(300)
anna.vypis()                                # Anna: 700 Kč


# Metoda vyber volá jinou metodu téhož účtu: self.muze_vybrat(castka).
# Přes self, protože jde o tentýž objekt, na kterém se volá vyber.
# Samotné muze_vybrat(castka) by skončilo hláškou NameError.
#
# muze_vybrat se dá použít i zvenku, třeba když se chceš jen zeptat:
if anna.muze_vybrat(500):
    print("Na nové boty to stačí.")         # Na nové boty to stačí.


# V první složce přibyla do slovníkové verze platba kartou, která
# pravidlo obešla. S třídou je platba kartou prostě výběr:
if not anna.vyber(3000):
    print("Platba zamítnuta.")              # Platba zamítnuta.
anna.vypis()                                # Anna: 700 Kč

# Co s účtem jde dělat, je napsané ve třídě, na jednom místě. Když za
# anna napíšeš tečku, VS Code ti metody rovnou nabídne. Pravidlo je
# napsané jen jednou. Kdyby banka povolila jít o 500 Kč do mínusu,
# změníš jen muze_vybrat.


# Poctivě: Python ti nezakáže změnit atribut napřímo.
#
#     anna.zustatek = -5000
#
# Projde to a pravidlo nikdo nezkontroluje. Platí dohoda: data objektu
# měníš jeho metodami. Třída tu cestu nezatarasí, jen udělá tu správnou
# nejsnazší a nejviditelnější.
