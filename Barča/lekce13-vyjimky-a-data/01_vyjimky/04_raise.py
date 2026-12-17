# ---------------------------------------------
#  raise: vyvolat chybu sama
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Účet z lekce 11 hlídá pravidla tak, že metoda vrátí False:
#
#     if not anna.vyber(5000):
#         print("Na tolik nemáš.")
#
# Konstruktor ale vrátit False nemůže. Když dostane záporný zůstatek,
# účet by vznikl rozbitý. Pro takové případy můžeš chybu vyvolat sama,
# slovem raise. Za ním napíšeš druh chyby a do závorky hlášku:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        if zustatek < 0:
            raise ValueError("Zůstatek nesmí být záporný.")
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"


anna = Ucet("Anna", 1000)
print(anna)                     # Účet Anna: 1000 Kč

# S Ucet("Eva", -5000) program spadne už při vytváření účtu:
#
#     ValueError: Zůstatek nesmí být záporný.
#
# Hláška je tvůj text. Rozbitý účet vůbec nevznikne. ValueError je
# druh chyby pro špatnou hodnotu, ten samý, který vyvolá int("ahoj").


# Kdo účet vytváří, může chybu chytit jako každou jinou. Za
# except ValueError napíšeš as a jméno proměnné. Do ní Python uloží
# chybu a ta se vypíše jako tvoje hláška:
try:
    eva = Ucet("Eva", -5000)
except ValueError as chyba:
    print(f"Účet nevznikl: {chyba}")    # Účet nevznikl: Zůstatek nesmí být záporný.


# Kdy False a kdy raise?
#
# - False je běžná odpověď „teď to nejde“: na účtu není dost peněz,
#   místo v kině je obsazené. Program s ní počítá a ptá se na ni if.
# - raise je pro hodnotu, která nedává smysl a se kterou se nedá
#   pokračovat: záporný zůstatek nového účtu, hodina 25.
#   Program buď spadne, nebo chybu chytí ten, kdo ví, co s ní.
