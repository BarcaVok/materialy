# ---------------------------------------------
#  Kde Python hledá metodu
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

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


class SporiciUcet(Ucet):
    def pripis_urok(self):
        self.zustatek += self.zustatek * 2 // 100


sporeni = SporiciUcet("Anna", 10000)

# Jak Python ví, co má udělat, když napíšeš sporeni.vloz(500)?
#
#   1. Podívá se do třídy objektu, do SporiciUcet. Je tam vloz? Není.
#   2. Podívá se do rodiče, do Ucet. Tam vloz je, tak ji zavolá.
#
#         ──────────────────────────────────────────
#         Ucet               __init__, __str__, vloz
#           ↑
#         SporiciUcet        pripis_urok
#         ──────────────────────────────────────────
#
# Šipka ukazuje od potomka k rodiči, stejným směrem Python hledá.
# Metody se nikam nekopírují. Jsou pořád jen ve třídě Ucet a Python je
# tam najde.
sporeni.vloz(500)
print(sporeni)              # Účet Anna: 10500 Kč

# self je pořád objekt před tečkou. Metoda vloz je napsaná ve třídě
# Ucet, ale self je v ní sporeni, takže se změní zůstatek spořicího
# účtu.


# Hledá se jen nahoru, nikdy dolů. Rodič o svých potomcích nic neví:
bezny = Ucet("Petra", 2000)
# bezny.pripis_urok()
#
#   AttributeError: 'Ucet' object has no attribute 'pripis_urok'
#
# Python hledal v Ucet a výš už nic není. Úrok má jen spořicí účet.


# Jakou třídu objekt má, ukáže type() z lekce 7:
print(type(sporeni))        # <class '__main__.SporiciUcet'>
print(type(bezny))          # <class '__main__.Ucet'>

# Spořicí účet je ale pořád druh účtu. Na to se ptá funkce isinstance:
# je tento objekt instance téhle třídy, nebo některého jejího potomka?
print(isinstance(sporeni, SporiciUcet))     # True
print(isinstance(sporeni, Ucet))            # True
print(isinstance(bezny, SporiciUcet))       # False

# Běžný účet není spořicí. Spořicí účet je ale účet.


# Ještě jedna věc, kterou teď poznáš. Každá třída v Pythonu dědí od
# třídy object, i když to nenapíšeš. Od ní mají všechny objekty pár
# metod, které umí každý objekt. Mezi nimi je i __str__.
#
# Proto se objekt bez vlastního __str__ vypsal v minulé lekci jako
# <__main__.Ucet object at 0x...>. Python hledal __str__ ve třídě Ucet,
# nenašel ho a našel ho až v object. Ten o účtu nic neví, a tak vypíše
# aspoň třídu a adresu v paměti.
#
#         ──────────────────────────────────────────────────────────
#         object             __str__ a další, které umí každý objekt
#           ↑
#         Ucet               __init__, __str__, vloz
#           ↑
#         SporiciUcet        pripis_urok
#         ──────────────────────────────────────────────────────────
