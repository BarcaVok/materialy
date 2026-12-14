# ---------------------------------------------
#  Skupiny: kategorie a jejich součty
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


# Kolik padlo za jídlo, kolik za bydlení? To je počítání po skupinách
# z lekce 9. Klíč je kategorie, hodnota součet. Minus před částkou
# obrátí výdaj na kladné číslo, ať se líp sčítá:
podle_kategorie = {}
for radek in vypis:
    if radek["castka"] < 0:
        kategorie = radek["kategorie"]
        vydaj = -radek["castka"]
        podle_kategorie[kategorie] = podle_kategorie.get(kategorie, 0) + vydaj

print(podle_kategorie)
# {'jídlo': 9801, 'bydlení': 49200, 'doprava': 2250, 'zábava': 2590}
#
# (Ukazuje to obrázek z_radku_skupiny.png.)


# Stejně spočítáš, kolik výdajů v každé kategorii bylo, a z obou
# slovníků průměr:
pocty = {}
for radek in vypis:
    if radek["castka"] < 0:
        kategorie = radek["kategorie"]
        pocty[kategorie] = pocty.get(kategorie, 0) + 1

for kategorie, soucet in podle_kategorie.items():
    prumer = soucet / pocty[kategorie]
    print(f"{kategorie}: {pocty[kategorie]}×, průměrně {prumer:.0f} Kč")
# jídlo: 12×, průměrně 817 Kč
# bydlení: 6×, průměrně 8200 Kč
# doprava: 5×, průměrně 450 Kč
# zábava: 7×, průměrně 370 Kč


# Slovník čísel se dá ukázat jako graf z textu. Jeden znak za každé
# dva tisíce korun:
for kategorie, soucet in podle_kategorie.items():
    print(f"{kategorie}: {'█' * (soucet // 2000)} {soucet} Kč")
# jídlo: ████ 9801 Kč
# bydlení: ████████████████████████ 49200 Kč
# doprava: █ 2250 Kč
# zábava: █ 2590 Kč

# Text krát číslo zopakuje text, to znáš z lekce 1.
