# Cvičení 1 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Spočítej, kolik bylo příjmů a kolik výdajů, a kolik dohromady
#    dělají. Výdaje vypiš jako kladné číslo:
#
#      Příjmy: 4×, celkem 116400 Kč
#      Výdaje: 30×, celkem 63841 Kč
#
#    Pak najdi největší příjem a vypiš, odkud přišel:
#
#      Největší příjem: Výplata, 38000 Kč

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
