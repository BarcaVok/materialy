# ---------------------------------------------
#  Metody a self
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Účet už má data. Teď ho naučíš s nimi pracovat. Funkce, která patří
# k účtu, se píše odsazeně uvnitř třídy, stejně jako __init__. Takové
# funkci se říká metoda:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 250)

# Metodu voláš přes tečku, jako upper u textu:
anna.vypis()            # Anna: 1000 Kč
petra.vypis()           # Petra: 250 Kč


# Metoda vypis je napsaná jen jednou, a přesto pokaždé vypíše jiný účet.
# Jak pozná, který?
#
# Pomůže self. Když napíšeš anna.vypis(), Python dosadí za self objekt
# anna. Při petra.vypis() je self petra.
#
#     self je vždycky objekt před tečkou.
#
# self.majitel je proto majitel toho účtu, na kterém metodu voláš.
#
# V __init__ to bylo stejné: self byl objekt, který se právě vytváří.
# V obou případech je self objekt, se kterým metoda pracuje.


# Porovnej metodu s funkcí, jakou bys napsala pro slovník:
#
#     def vypis(ucet):
#         print(f"{ucet['majitel']}: {ucet['zustatek']} Kč")
#
#     vypis(anna)
#
# Je to skoro totéž. Funkce se přestěhovala do třídy, první parametr se
# jmenuje self a místo ucet["majitel"] je self.majitel. Objekt, který
# funkce dostávala v závorce, teď stojí před tečkou.


# Metoda může mít i další parametry. self je vždycky první, za ním jsou
# ostatní. Při volání píšeš jen ty ostatní, self dosadí Python:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

    def vloz(self, castka):
        self.zustatek += castka

    def v_eurech(self, kurz):
        return self.zustatek / kurz


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 250)

anna.vloz(500)          # self je anna, castka je 500
anna.vypis()            # Anna: 1500 Kč
petra.vypis()           # Petra: 250 Kč

# Změnil se jen Annin účet. Metoda vloz změnila atribut zustatek
# objektu před tečkou a ostatních účtů se nedotkla.
#
# (Ukazuje to obrázek self_pred_teckou.png.)


# Metoda může taky vracet výsledek, stejně jako funkce z lekce 5.
# v_eurech nic nevypíše, jen spočítá zůstatek v eurech a vrátí ho:
eura = petra.v_eurech(25)
print(eura)                     # 10.0
print(f"Anna má {anna.v_eurech(25):.2f} €.")      # Anna má 60.00 €.


# Jméno self je dohoda. Python by vzal i jiné, ale každý, kdo čte kód
# v Pythonu, čeká self. Drž se ho.
