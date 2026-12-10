# Řešení bonusu 2 – Přepsání a super()
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Firma počítá výplaty. Třída Zamestnanec je hotová.
#
#    Napiš dva potomky:
#    - Manazerka má navíc měsíční bonus. vyplata vrátí to, co vrací
#      rodič, plus bonus,
#    - Brigadnice nemá mzdu, ale hodinovou sazbu a počet odpracovaných
#      hodin. Rodiči předá jméno a mzdu 0. vyplata vrátí sazbu krát
#      hodiny.
#
#    __str__ nepřepisuj. Pak spočítej, kolik firma zaplatí celkem:
#
#      Eva: 40000 Kč
#      Jana: 70000 Kč
#      Lucie: 4000 Kč
#      Celkem: 114000 Kč
#
#    Eva má mzdu 40000. Jana má mzdu 60000 a bonus 10000. Lucie má
#    sazbu 200 Kč a odpracovala 20 hodin.

class Zamestnanec:
    def __init__(self, jmeno, mzda):
        self.jmeno = jmeno
        self.mzda = mzda

    def __str__(self):
        return f"{self.jmeno}: {self.vyplata()} Kč"

    def vyplata(self):
        return self.mzda


class Manazerka(Zamestnanec):
    def __init__(self, jmeno, mzda, bonus):
        super().__init__(jmeno, mzda)
        self.bonus = bonus

    def vyplata(self):
        return super().vyplata() + self.bonus


class Brigadnice(Zamestnanec):
    def __init__(self, jmeno, sazba, hodin):
        super().__init__(jmeno, 0)
        self.sazba = sazba
        self.hodin = hodin

    def vyplata(self):
        return self.sazba * self.hodin


lide = [
    Zamestnanec("Eva", 40000),
    Manazerka("Jana", 60000, 10000),
    Brigadnice("Lucie", 200, 20),
]

celkem = 0
for clovek in lide:
    print(clovek)
    celkem += clovek.vyplata()
print(f"Celkem: {celkem} Kč")

# Cyklus se neptá, kdo je manažerka a kdo brigádnice. Každého se jen
# zeptá na vyplata() a každý odpoví po svém. Víc o tom v další složce.
