# ---------------------------------------------
#  Dědit, nebo ne?
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Dědičnost je silná, a proto láká používat ji všude. Většinou ji
# nepotřebuješ. Pár pravidel, která ti pomůžou rozhodnout:
#
# 1. Dědit jen tehdy, když potomek JE druh rodiče. Spořicí účet je
#    účet. Kotě je zvířátko. Ověř to větou nahlas.
#
# 2. Když jedna věc jinou MÁ, nedědí. Banka má účty, košík má položky,
#    sál v kině má sedadla. Ta druhá věc patří do atributu.
#
# 3. Nedědit jen proto, že by se hodila jedna metoda. Tady je špatný
#    nápad, který vypadá chytře:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        return True


class Kasicka(Ucet):
    def rozbij(self):
        obsah = self.zustatek
        self.zustatek = 0
        return obsah


prasatko = Kasicka("Ema")
prasatko.vloz(50)
print(prasatko)             # Účet Ema: 50 Kč

# Kasička potřebovala vloz, a tak se zdálo rozumné, aby dědila od
# účtu. Jenže se teď vypisuje jako „Účet“. A až Ucet dostane
# uzávěrku s poplatkem z prvního souboru, kasička ji zdědí taky
# a banka bude prasátku strhávat 30 Kč měsíčně. Kasička žádný účet
# není. Lepší je napsat jí vlastní malou třídu, i když se metoda vloz
# zopakuje.
#
# 4. Strom tříd drž nízký. Rodič a potomek, nanejvýš ještě vnuk. Když
#    musíš hledat metodu přes pět tříd nahoru, nikdo se v kódu
#    nevyzná.
#
# 5. Začni bez dědičnosti. Až uvidíš dvě třídy, které mají hodně
#    společného, přesuň společné do rodiče. Přesně tak to bylo
#    se spořicím účtem na začátku lekce.


# Dědičnost potkáš i v samotném Pythonu. Chyby, které znáš z lekce 7,
# jsou taky třídy a tvoří strom:
print(ZeroDivisionError.__mro__)

# (<class 'ZeroDivisionError'>, <class 'ArithmeticError'>,
#  <class 'Exception'>, <class 'BaseException'>, <class 'object'>)
#
# __mro__ je pořadí, ve kterém Python hledá metody. Je to ta samá cesta
# nahoru, kterou sis kreslila v první složce. Dělení nulou je druh
# aritmetické chyby a ta je druh chyby (Exception). Na konci je
# object, od kterého dědí všechno.
#
# V příští lekci se naučíš chyby zachytávat, aby program nespadl. Tam
# se ti tenhle strom bude hodit: kdo zachytí ArithmeticError, zachytí
# i dělení nulou, protože dělení nulou je druh aritmetické chyby.
