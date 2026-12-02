# Řešení cvičení 1 – Přepsání a super()
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Třída Tvar je hotová. Umí se vypsat, ale obsah obecného tvaru nezná,
# a tak vrací 0.
#
#    Napiš dva potomky třídy Tvar:
#    - Obdelnik dostane šířku a výšku. Ve svém __init__ zavolá
#      super().__init__("obdélník") a pak si uloží šířku a výšku,
#    - Kruh dostane poloměr. Rodiči předá název "kruh".
#
#    Oba potomci přepíšou metodu obsah. Obsah kruhu je 3.14 krát
#    poloměr krát poloměr. __str__ nepřepisuj.
#
#    Vytvoř seznam tvarů a každý vypiš:
#
#      tvar: obsah 0.00
#      obdélník: obsah 12.00
#      kruh: obsah 78.50
#
#    Seznam obsahuje Tvar(), Obdelnik(3, 4) a Kruh(5).
#
#    Všimni si, že __str__ je napsaný jen v Tvar, a přesto vypíše
#    u každého tvaru správný obsah. Proč?

class Tvar:
    def __init__(self, nazev="tvar"):
        self.nazev = nazev

    def __str__(self):
        return f"{self.nazev}: obsah {self.obsah():.2f}"

    def obsah(self):
        return 0


class Obdelnik(Tvar):
    def __init__(self, sirka, vyska):
        super().__init__("obdélník")
        self.sirka = sirka
        self.vyska = vyska

    def obsah(self):
        return self.sirka * self.vyska


class Kruh(Tvar):
    def __init__(self, polomer):
        super().__init__("kruh")
        self.polomer = polomer

    def obsah(self):
        return 3.14 * self.polomer * self.polomer


tvary = [Tvar(), Obdelnik(3, 4), Kruh(5)]
for tvar in tvary:
    print(tvar)

# __str__ je napsaný v Tvar a volá self.obsah(). self je tvar, který
# se zrovna vypisuje, a Python hledá obsah od jeho třídy. U obdélníku
# najde obsah v Obdelnik, u kruhu v Kruh a jen u obecného tvaru dojde
# až do Tvar. Rodič tak umí použít metodu, kterou napíše až potomek.
