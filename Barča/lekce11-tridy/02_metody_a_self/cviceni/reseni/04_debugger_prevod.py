# Řešení cvičení 4 – Metody a self
# Opravený program. Pod ním je, jak se ta chyba našla.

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
        if not self.vyber(castka):
            return False
        komu.vloz(castka)
        return True


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 500)

anna.preved(petra, 200)

anna.vypis()
petra.vypis()


# Původně program vypsal Anna: 1200 Kč a Petra: 300 Kč. Peníze tekly
# opačným směrem.
#
# Po Step Into do preved je v panelu Variables self s majitelem Anna
# a komu s majitelem Petra. Na řádku komu.vyber(castka) se po dalším
# Step Into ocitneš ve vyber a self je tam Petra: vybíralo se z jejího
# účtu. Ve vloz je pak self Anna.
#
# self je v každé metodě objekt před tečkou. Vybírat se má z účtu, který
# posílá, tedy self.vyber(castka). Vložit na ten, který dostává, tedy
# komu.vloz(castka).
