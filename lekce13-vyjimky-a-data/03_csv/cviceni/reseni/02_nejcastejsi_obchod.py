# Řešení cvičení 2 – CSV
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Za co platíš nejčastěji? Spočítej u výdajů, kolikrát se objevil
#    každý popis, a najdi ten nejčastější. Vypiš, kolikrát tam byl
#    a kolik jsi tam celkem nechala:
#
#      Nejčastěji: Albert, 6×, celkem 2753 Kč
#
#    Proč 6, když je Albert ve vypis.csv sedmkrát?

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

pocty = {}
for radek in vypis:
    if radek["castka"] < 0:
        popis = radek["popis"]
        pocty[popis] = pocty.get(popis, 0) + 1

nejcastejsi = None
nejvic = 0
for popis, pocet in pocty.items():
    if pocet > nejvic:
        nejcastejsi = popis
        nejvic = pocet

celkem = 0
for radek in vypis:
    if radek["popis"] == nejcastejsi and radek["castka"] < 0:
        vydaj = -radek["castka"]
        celkem += vydaj

print(f"Nejčastěji: {nejcastejsi}, {nejvic}×, celkem {celkem} Kč")

# Sedmý Albert je řádek bez částky. nacti_vypis ho přeskočila, a tak
# v seznamu vypis není.
