# Bonus 2 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv a funkce nacti_vypis je hotová, jako
#    v cvičeních.
#
#    Spočítej výdaje podle kategorií jako v souboru 04_skupiny.py
#    a zapiš je do nového CSV souboru kategorie.csv vedle programu:
#
#      kategorie,vydaje,pocet
#      jídlo,9801,12
#      bydlení,49200,6
#      doprava,2250,5
#      zábava,2590,7
#
#    Zapisuje se přes csv.DictWriter. Dostane soubor a seznam sloupců
#    (fieldnames). writeheader zapíše první řádek s názvy sloupců
#    a writerow zapíše jeden slovník jako řádek:
#
#        zapis = csv.DictWriter(soubor, fieldnames=["kategorie", "vydaje", "pocet"])
#        zapis.writeheader()
#        zapis.writerow({"kategorie": "jídlo", "vydaje": 9801, "pocet": 12})
#
#    Soubor otevři s mode="w" a newline="". Bez newline="" by na
#    Windows mezi řádky vznikly prázdné řádky.
#
#    Hotový soubor otevři ve VS Code. Jde otevřít i v Excelu nebo
#    v Google Tabulkách.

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
