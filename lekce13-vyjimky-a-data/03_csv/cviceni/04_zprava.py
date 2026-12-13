# Cvičení 4 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Spočítej příjmy, výdaje a výdaje podle kategorií a zapiš je jako
#    zprávu do souboru zprava.txt vedle programu. Zápis do souboru znáš
#    ze souboru 03_zapis.py ve složce o souborech: mode="w" a print
#    s file=soubor. print(file=soubor) bez textu zapíše prázdný řádek.
#
#    Na obrazovku vypiš jen:
#
#      Zpráva je v souboru zprava.txt.
#
#    V souboru zprava.txt pak má být:
#
#      Výpis za leden až březen 2026
#
#      Příjmy:  116400 Kč
#      Výdaje:  63841 Kč
#      Zbylo:   52559 Kč
#
#      Výdaje podle kategorií:
#        jídlo: 9801 Kč (15 %)
#        bydlení: 49200 Kč (77 %)
#        doprava: 2250 Kč (4 %)
#        zábava: 2590 Kč (4 %)
#
#    Podíl kategorie je její součet děleno všemi výdaji, krát 100.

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
