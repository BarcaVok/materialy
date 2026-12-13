# Cvičení 4 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Postav tabulku výdajů měsíc → kategorie → součet jako v souboru
#    05_tabulka.py. Pak u každé kategorie spočítej, o kolik se výdaje
#    změnily mezi lednem a březnem, a najdi kategorii, která narostla
#    nejvíc:
#
#      jídlo: +376 Kč
#      bydlení: +0 Kč
#      doprava: +280 Kč
#      zábava: +1370 Kč
#      Nejvíc narostla zábava.
#
#    Znaménko + před číslem napíše f-string {rozdil:+}.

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
