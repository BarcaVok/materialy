# Cvičení 2 – Třídy v praxi
# Doplň kód pod zadání a soubor spusť (Run).

# Třída Sal je ze souboru 03_zapouzdreni.py. Pod ní je funkce zobraz
#    z kina v lekci 10. Doplň do třídy:
#    - __str__ místo funkce zobraz. Pozor, zobraz vypisuje, __str__
#      musí text vrátit. Řádky skládej do seznamu a spoj je pomocí
#      "\n".join(radky), jako v košíku. Funkci zobraz pak smaž,
#    - metodu pocet_volnych, která vrátí počet volných míst.
#
#    Pak spusť program dole. Má vypsat:
#
#              1 2 3 4 5
#      řada 1  . . . . .
#      řada 2  . . X . .
#      řada 3  . . . . X
#      Volných míst: 13
#              1 2 3
#      řada 1  . . .
#      řada 2  . . .
#
#    Druhý sál je menší a nikdo v něm nesedí. Na tom je vidět, k čemu je
#    třída: dva sály, každý se svými daty, a metody napsané jen jednou.

class Sal:
    def __init__(self, rady, mist):
        self.mista = []
        for i in range(rady):
            rada = []
            for j in range(mist):
                rada.append(None)
            self.mista.append(rada)

    def je_volno(self, rada, misto):
        return self.mista[rada - 1][misto - 1] is None

    def rezervuj(self, rada, misto, jmeno):
        if not self.je_volno(rada, misto):
            return False
        self.mista[rada - 1][misto - 1] = jmeno
        return True

    def zrus(self, rada, misto):
        if self.je_volno(rada, misto):
            return False
        self.mista[rada - 1][misto - 1] = None
        return True


def zobraz(sal):
    cisla = []
    for misto in range(1, len(sal[0]) + 1):
        cisla.append(str(misto))
    print("        " + " ".join(cisla))

    for cislo_rady, rada in enumerate(sal, start=1):
        znaky = []
        for jmeno in rada:
            if jmeno is None:
                znaky.append(".")
            else:
                znaky.append("X")
        print(f"řada {cislo_rady}  " + " ".join(znaky))


velky = Sal(3, 5)
velky.rezervuj(2, 3, "Anna")
velky.rezervuj(3, 5, "Eva")
print(velky)
print(f"Volných míst: {velky.pocet_volnych()}")

maly = Sal(2, 3)
print(maly)
