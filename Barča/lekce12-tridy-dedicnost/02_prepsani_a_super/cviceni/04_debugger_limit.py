# Cvičení 4 – Přepsání a super()
# Spusť soubor (Run). Výsledek je špatný. Najdi chybu debuggerem.

# Tomáš má dětský účet s limitem 500 Kč na jeden výběr. Program má
# vypsat:
#
#     Tolik najednou nejde.
#     Účet Tomáš: 1700 Kč
#
#   Nic nespadne, jen limit nefunguje. Dej breakpoint na řádek
#   if not tomas.vyber(800): a spusť debugger. Na tom řádku zmáčkni
#   Step Into a pak znovu Step Into, až se dostaneš do muze_vybrat.
#   Ve které třídě ta metoda je? Ve které by být měla? V panelu
#   Variables se podívej, co je tomas zač.

class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        return True


class DetskyUcet(Ucet):
    def __init__(self, majitel, zustatek=0, limit=500):
        super().__init__(majitel, zustatek)
        self.limit = limit

    def muze_vybrat(self, castka):
        return super().muze_vybrat(castka) and castka <= self.limit


tomas = Ucet("Tomáš", 2000)

if not tomas.vyber(800):
    print("Tolik najednou nejde.")
tomas.vyber(300)
print(tomas)
