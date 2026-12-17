# ---------------------------------------------
#  Sloupec, filtr a největší hodnota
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


# Výpis je seznam řádků. Často ale potřebuješ jen jeden sloupec, třeba
# všechny částky. Projdeš řádky a z každého vezmeš jednu hodnotu:
castky = []
for radek in vypis:
    castky.append(radek["castka"])

print(castky[:5])           # [-412, -14500, -550, -1286, -180]
print(sum(castky))          # 52559

# Součet všech částek je, o kolik peněz za tři měsíce přibylo.


# Filtr: jen řádky, které splňují podmínku. Výdaje jsou záporné:
vydaje = []
for radek in vypis:
    if radek["castka"] < 0:
        vydaje.append(radek)

print(len(vydaje))          # 30

# Filtr nechává celé řádky, ne jen částky. U každého výdaje tak pořád
# víš, kdy byl a za co.


# Největší výdaj je ten nejvíc záporný. Hledá se podobně jako vítězná
# písnička v lekci 9, jen si pamatuješ celý řádek. Tam se začínalo
# s None, tady rovnou s prvním výdajem: je to skutečný řádek, se kterým
# jde porovnávat, a cyklus ho vymění, až najde větší výdaj:
nejvetsi = vydaje[0]
for radek in vydaje:
    if radek["castka"] < nejvetsi["castka"]:
        nejvetsi = radek

print(f"Nejvíc stál {nejvetsi['popis']}: {-nejvetsi['castka']} Kč")
# Nejvíc stál Nájem: 14500 Kč

# Minus před nejvetsi['castka'] udělá z výdaje kladné číslo, ať se
# líp čte.
#
# Tři kroky, které se v práci s daty opakují pořád dokola:
#
# - sloupec:  ze seznamu řádků seznam jedné hodnoty
# - filtr:    ze seznamu řádků jen některé řádky
# - hledání:  z řádků ten jeden, který je v něčem nej
