# ---------------------------------------------
#  Potomek to umí jinak
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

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


# Zatím potomci jen něco přidávali. Spořicí účet se ale nemá vypisovat
# jako běžný. Má být vidět, že je spořicí.
#
# Stačí, když potomek napíše metodu se stejným jménem, jakou má rodič:
class SporiciUcet(Ucet):
    def __str__(self):
        return f"Spořicí účet {self.majitel}: {self.zustatek} Kč"

    def pripis_urok(self):
        self.zustatek += self.zustatek * 2 // 100


bezny = Ucet("Anna", 3000)
sporeni = SporiciUcet("Anna", 10000)
print(bezny)                # Účet Anna: 3000 Kč
print(sporeni)              # Spořicí účet Anna: 10000 Kč

# Python hledá metodu od třídy objektu nahoru a vezme první, kterou
# najde. U spořicího účtu najde __str__ hned ve SporiciUcet a k té
# v Ucet se vůbec nedostane. Tomu se říká přepsání metody.
#
# Ucet se nezměnil. Běžný účet se vypisuje pořád stejně.


# Teď to hlavní. Dětský účet má navíc pravidlo: najednou jde vybrat
# nejvýš 500 Kč. Potomek přepíše jen metodu, která rozhoduje, jestli
# výběr projde:
class DetskyUcet(Ucet):
    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek and castka <= 500


tomas = DetskyUcet("Tomáš", 2000)

if not tomas.vyber(800):
    print("Tolik najednou nejde.")      # Tolik najednou nejde.
tomas.vyber(300)
print(tomas)                # Účet Tomáš: 1700 Kč

# Metodu vyber přece DetskyUcet nemá. Je napsaná v Ucet a volá
# self.muze_vybrat(castka). Která muze_vybrat se zavolá?
#
# self je tomas a Python hledá od třídy objektu, tedy od DetskyUcet.
# Tam muze_vybrat je, tak zavolá tu. Na to, že vyber je napsaná
# v rodiči, nezáleží. Rozhoduje, čím je objekt před tečkou.
#
#     ────────────────────────────────────────────
#     tomas.vyber(800)
#       → vyber:        DetskyUcet nemá, Ucet má
#       → muze_vybrat:  DetskyUcet má, vezme se ta
#     ────────────────────────────────────────────
#
# (Ukazuje to obrázek kde_python_hleda.png.)


# A preved? Ta volá self.vyber a vyber volá self.muze_vybrat. Limit
# proto platí i pro převod, aniž bys preved jakkoli měnila:
petra = Ucet("Petra")
if not tomas.preved(petra, 1000):
    print("Převod neprošel.")           # Převod neprošel.

# Pravidlo dětského účtu je napsané na jednom místě a všechny metody,
# které ho potřebují, ho samy najdou.
