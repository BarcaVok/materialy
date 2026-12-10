# ---------------------------------------------
#  Seznam objektů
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


# Objekty můžeš dát do seznamu jako jakékoli jiné hodnoty. Je to jako
# seznam slovníků z lekce 9, jen místo slovníků jsou v něm účty:
ucty = [
    Ucet("Anna", 1000),
    Ucet("Petra", 250),
    Ucet("Jana", 4000),
]

for ucet in ucty:
    print(ucet)
# Účet Anna: 1000 Kč
# Účet Petra: 250 Kč
# Účet Jana: 4000 Kč


# V cyklu pracuješ s každým účtem přes jeho atributy a metody.
# Kolik je v bance celkem:
celkem = 0
for ucet in ucty:
    celkem += ucet.zustatek
print(f"V bance je {celkem} Kč.")       # V bance je 5250 Kč.

# Banka každému připíše odměnu 100 Kč:
for ucet in ucty:
    ucet.vloz(100)
print(ucty[1])                          # Účet Petra: 350 Kč


# Hledání účtu podle majitele. Funkce vrátí celý objekt, nebo None,
# když takový účet není. najdi je obyčejná funkce, ne metoda. Nepatří
# k jednomu účtu, pracuje se seznamem účtů:
def najdi(ucty, majitel):
    for ucet in ucty:
        if ucet.majitel == majitel:
            return ucet
    return None


jana = najdi(ucty, "Jana")
print(jana)                             # Účet Jana: 4100 Kč

if najdi(ucty, "Eva") is None:
    print("Eva tu účet nemá.")          # Eva tu účet nemá.


# Účet s nejvíc penězi najdeš stejně jako největší číslo v seznamu.
# Jen si pamatuješ celý účet, ne jen číslo:
nejbohatsi = ucty[0]
for ucet in ucty:
    if ucet.zustatek > nejbohatsi.zustatek:
        nejbohatsi = ucet
print(f"Nejvíc má {nejbohatsi.majitel}.")   # Nejvíc má Jana.


# Seznam drží ty samé účty, ne kopie. jana a ucty[2] jsou jeden objekt,
# jako dvě jména pro jeden seznam v lekci 8:
jana.vloz(1)
print(ucty[2])                          # Účet Jana: 4101 Kč
