# ---------------------------------------------
#  Chyby, na které narazíš
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# U dědičnosti se opakuje pár chyb. Tady je správná verze:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"


class SporiciUcet(Ucet):
    def __init__(self, majitel, zustatek=0, sazba=2):
        super().__init__(majitel, zustatek)
        self.sazba = sazba

    def pripis_urok(self):
        self.zustatek += self.zustatek * self.sazba // 100


sporeni = SporiciUcet("Anna", 10000)
sporeni.pripis_urok()
print(sporeni)              # Účet Anna: 10200 Kč

# Rozbité verze jsou v komentářích, aby soubor doběhl.


# 1. Potomek má vlastní __init__, ale nezavolá rodičův:
#
#     def __init__(self, majitel, zustatek=0, sazba=2):
#         self.sazba = sazba
#
#     sporeni.pripis_urok()
#     AttributeError: 'SporiciUcet' object has no attribute 'zustatek'
#
# __init__ potomka přepsal ten z Ucet, a tak majitele a zůstatek nikdo
# nenastavil. Program spadne až o kus dál, u první metody, která
# zůstatek potřebuje. Když objektu chybí atribut, který má mít každý
# účet, podívej se, jestli __init__ potomka volá super().__init__.


# 2. super().__init__ bez argumentů:
#
#     super().__init__()
#
#     TypeError: Ucet.__init__() missing 1 required positional argument: 'majitel'
#
# Rodičovský __init__ potřebuje to samé co vždycky. Potomek mu to musí
# předat. self se nepíše ani tady.


# 3. super bez závorek:
#
#     super.__init__(majitel, zustatek)
#
#     TypeError: descriptor '__init__' requires a 'super' object but received a 'str'
#
# Hláška je zmatená, ale znamená jediné: za super patří (). Pozor,
# na konci zprávy může podle verze Pythonu být i jiný typ než 'str'.


# 4. Zapomenutý rodič v závorce:
#
#     class SporiciUcet:
#         def pripis_urok(self):
#             ...
#
#     SporiciUcet("Anna", 10000)
#     TypeError: SporiciUcet() takes no arguments
#
# Bez (Ucet) za názvem třída od účtu nic nedědí. Nemá __init__, a tak
# nechce žádné argumenty. Stejná hláška jako v minulé lekci u překlepu
# v __init__.


# 5. Překlep v názvu přepisované metody:
#
#     class DetskyUcet(Ucet):
#         def muze_vybirat(self, castka):
#             ...
#
# Tohle nespadne vůbec. Python nemá jak poznat, že jsi chtěla přepsat
# muze_vybrat. Prostě přidá novou metodu muze_vybirat, kterou nikdo
# nevolá, a dětský účet hlídá jen pravidla běžného účtu. Když se
# přepsaná metoda „nechytá“, porovnej oba názvy písmeno po písmenu,
# nebo do ní dej breakpoint a podívej se, jestli se do ní debugger
# vůbec dostane.


# 6. Rodič definovaný až pod potomkem:
#
#     class SporiciUcet(Ucet):
#         ...
#
#     class Ucet:
#         ...
#
#     NameError: name 'Ucet' is not defined
#
# Python čte soubor odshora. Když dojde k class SporiciUcet(Ucet), musí
# už Ucet znát. Rodič patří nad potomka.
