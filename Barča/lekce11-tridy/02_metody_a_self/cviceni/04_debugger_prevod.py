# Cvičení 4 – Metody a self
# Spusť soubor (Run). Výsledek je špatný. Najdi chybu debuggerem.

# Anna posílá Petře 200 Kč. Program má vypsat:
#
#     Anna: 800 Kč
#     Petra: 700 Kč
#
#   Nic nespadne, jen čísla nesedí. Dej breakpoint na řádek
#   anna.preved(petra, 200) a spusť debugger. Na tom řádku zmáčkni
#   Step Into. V panelu Variables rozbal self a komu a podívej se, který
#   účet je který. Pak krokuj dál a sleduj, z kterého účtu peníze
#   ubydou. Když vstoupíš do vyber a vloz, podívej se, kdo je self tam.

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

    def preved(self, komu, castka):
        if not komu.vyber(castka):
            return False
        self.vloz(castka)
        return True


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 500)

anna.preved(petra, 200)

anna.vypis()
petra.vypis()
