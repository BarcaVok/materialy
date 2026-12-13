# ---------------------------------------------
#  Zpráva do souboru
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

import csv
from pathlib import Path

slozka = Path(__file__).parent


# Funkce nacti_vypis ze souboru 02_vse_je_text.py:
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
# Přeskakuji 2026-01-30 Albert: ''
# Přeskakuji 2026-03-25 Kino Aero: 'abc'


# Všechno z lekce dohromady: načíst a uklidit data, spočítat skupiny
# a výsledek zapsat do souboru, který můžeš někomu poslat.
prijmy = 0
vydaje = 0
podle_kategorie = {}

for radek in vypis:
    castka = radek["castka"]
    if castka > 0:
        prijmy += castka
    else:
        vydaj = -castka
        vydaje += vydaj
        kategorie = radek["kategorie"]
        podle_kategorie[kategorie] = podle_kategorie.get(kategorie, 0) + vydaj

with open(slozka / "zprava.txt", mode="w", encoding="utf-8") as soubor:
    print("Výpis za leden až březen 2026", file=soubor)
    print(file=soubor)
    print(f"Příjmy:  {prijmy} Kč", file=soubor)
    print(f"Výdaje:  {vydaje} Kč", file=soubor)
    print(f"Zbylo:   {prijmy - vydaje} Kč", file=soubor)
    print(file=soubor)
    print("Výdaje podle kategorií:", file=soubor)
    for kategorie, soucet in podle_kategorie.items():
        podil = soucet / vydaje * 100
        print(f"  {kategorie}: {soucet} Kč ({podil:.0f} %)", file=soubor)

print("Zpráva je v souboru zprava.txt.")    # Zpráva je v souboru zprava.txt.

# Ve zprava.txt teď je:
#
#     Výpis za leden až březen 2026
#
#     Příjmy:  116400 Kč
#     Výdaje:  63841 Kč
#     Zbylo:   52559 Kč
#
#     Výdaje podle kategorií:
#       jídlo: 9801 Kč (15 %)
#       bydlení: 49200 Kč (77 %)
#       doprava: 2250 Kč (4 %)
#       zábava: 2590 Kč (4 %)
#
# print(file=soubor) bez textu zapíše prázdný řádek, stejně jako print()
# na obrazovku.
#
# Zbylo vyšlo stejně jako součet všech částek v souboru
# 03_sloupec_a_filtr.py. Když dva různé výpočty dají stejné číslo, je
# to dobrá kontrola, že oba počítají správně.
