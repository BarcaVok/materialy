# Řešení cvičení 3 – Přepsání a super()
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Některé účty smějí jít do mínusu. Bance se to říká kontokorent:
# s kontokorentem 1000 Kč můžeš mít na účtu až -1000 Kč.
#
#    Třída Ucet je hotová. Napiš jejího potomka UcetSKontokorentem:
#    - __init__ dostane majitele, zůstatek a kontokorent (výchozí 1000).
#      Majitele a zůstatek nastaví přes super(),
#    - přepíše muze_vybrat: vybrat jde kladná částka, když po výběru
#      nebude zůstatek menší než minus kontokorent,
#    - přepíše __str__ tak, že k textu rodiče přidá kontokorent.
#
#    vyber ani preved nepřepisuj. Vyzkoušej:
#
#      Účet Jana: 300 Kč, kontokorent 1000 Kč
#      Účet Jana: -500 Kč, kontokorent 1000 Kč
#      Na tolik kontokorent nestačí.
#      Účet Jana: -900 Kč, kontokorent 1000 Kč
#      Účet Petra: 400 Kč
#
#    Jana má 300 Kč. Vybere 800, pak zkusí vybrat 600 a nakonec pošle
#    Petře 400 Kč.
#
#    Ještě se zamysli: šlo by v muze_vybrat použít
#    super().muze_vybrat(castka) jako u dětského účtu? Odpověz komentářem.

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


class UcetSKontokorentem(Ucet):
    def __init__(self, majitel, zustatek=0, kontokorent=1000):
        super().__init__(majitel, zustatek)
        self.kontokorent = kontokorent

    def __str__(self):
        return f"{super().__str__()}, kontokorent {self.kontokorent} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and self.zustatek - castka >= -self.kontokorent


jana = UcetSKontokorentem("Jana", 300)
petra = Ucet("Petra")
print(jana)

jana.vyber(800)
print(jana)

if not jana.vyber(600):
    print("Na tolik kontokorent nestačí.")

jana.preved(petra, 400)
print(jana)
print(petra)

# super().muze_vybrat tady použít nejde. Rodič pustí výběr jen do výše
# zůstatku, a to je přísnější, než chceme. Dětský účet pravidlo rodiče
# zpřísňoval (rodič a k tomu limit), proto mohl rodiče zavolat.
# Kontokorent pravidlo povoluje víc, a tak ho musí napsat celé znovu.
#
# vyber a preved fungují beze změny. Obě volají self.muze_vybrat
# a Python najde tu z UcetSKontokorentem.
