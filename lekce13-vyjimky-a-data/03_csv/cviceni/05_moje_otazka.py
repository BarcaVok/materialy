# Cvičení 5 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Vymysli si vlastní otázku na výpis a odpověz na ni programem.
#    Nápady:
#
#    - Za co přesně padly peníze v kategorii zábava?
#    - Kolik stála doprava, kdyby se jezdilo jen s Lítačkou, bez taxi?
#    - Který den v měsíci se utrácí nejvíc?
#
#    Na začátek napiš otázku do komentáře. Výsledek vypiš tak, aby mu
#    rozuměl i někdo, kdo program nečetl.

import csv
from pathlib import Path

slozka = Path(__file__).parent


# Funkce z lekce, hotová. Nic na ní neměň:
def nacti_vypis(cesta):
    with open(cesta, encoding="utf-8", newline="") as soubor:
        radky = list(csv.DictReader(soubor))

    vypis = []
    for radek in radky:
        text = radek["castka"].replace(" ", "")
        try:
            radek["castka"] = int(text)
            vypis.append(radek)
        except ValueError:
            print(f"Přeskakuji {radek['datum']} {radek['popis']}: '{radek['castka']}'")
    return vypis


vypis = nacti_vypis(slozka / "vypis.csv")
