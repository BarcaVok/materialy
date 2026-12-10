# Řešení cvičení 4 – Přepsání a super()
# Opravený program. Pod ním je, jak se ta chyba našla.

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


tomas = DetskyUcet("Tomáš", 2000)

if not tomas.vyber(800):
    print("Tolik najednou nejde.")
tomas.vyber(300)
print(tomas)


# Třída DetskyUcet byla v pořádku. Chyba byla až na řádku
#
#     tomas = Ucet("Tomáš", 2000)
#
# Tomáš dostal obyčejný účet, a ten o limitu nic neví.
#
# Po druhém Step Into se debugger ocitl v muze_vybrat třídy Ucet, ne
# v DetskyUcet. V panelu Variables byl tomas vidět jako Ucet object,
# a neměl ani atribut limit. Python hledá metodu od třídy objektu,
# a když je objekt obyčejný účet, k DetskyUcet se nikdy nedostane.
#
# Bez opravy program vypsal Účet Tomáš: 900 Kč a hlášku o limitu
# vůbec ne.
