# Bonus 2 – Přepsání a super()
# Doplň kód pod zadání a soubor spusť (Run).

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
