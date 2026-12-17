# Řešení cvičení 2 – Třída a instance
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Film. Konstruktor dostane název, rok a hodnocení
#    v procentech a uloží je do atributů.
#
#    Pak vytvoř dva filmy a vypiš, který má lepší hodnocení a kolik let
#    je mezi nimi:
#
#      Lepší hodnocení má Pelíšky (90 %).
#      Mezi filmy je 8 let.
#
#    Pelíšky jsou z roku 1999 s hodnocením 90 %, Vratné lahve z roku
#    2007 s hodnocením 79 %.


class Film:
    def __init__(self, nazev, rok, hodnoceni):
        self.nazev = nazev
        self.rok = rok
        self.hodnoceni = hodnoceni


pelisky = Film("Pelíšky", 1999, 90)
lahve = Film("Vratné lahve", 2007, 79)

# Do proměnné jde uložit celý objekt, ne jen jeden jeho údaj.
if pelisky.hodnoceni > lahve.hodnoceni:
    lepsi = pelisky
else:
    lepsi = lahve

print(f"Lepší hodnocení má {lepsi.nazev} ({lepsi.hodnoceni} %).")

# abs z lekce 3 vrátí rozdíl bez znaménka, takže na pořadí filmů
# nezáleží.
print(f"Mezi filmy je {abs(pelisky.rok - lahve.rok)} let.")
