# Cvičení 1 – Přepsání a super()
# Doplň kód pod zadání a soubor spusť (Run).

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
