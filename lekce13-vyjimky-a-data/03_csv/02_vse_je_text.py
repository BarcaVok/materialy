# ---------------------------------------------
#  V CSV je všechno text
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

import csv
from pathlib import Path

slozka = Path(__file__).parent

with open(slozka / "vypis.csv", encoding="utf-8", newline="") as soubor:
    radky = list(csv.DictReader(soubor))

# Částka v minulém souboru vypadala jako číslo, ale je to text:
print(type(radky[0]["castka"]))         # <class 'str'>

# Sečíst ji tak nejde:
#
#     radky[0]["castka"] + 100
#     TypeError: can only concatenate str (not "int") to str
#
# CSV neví nic o číslech. Co je číslo, musíš převést sama, int nebo
# float. A data ze světa bývají špinavá. Projdi vypis.csv v editoru
# a najdeš:
#
#     2026-01-30,Albert,jídlo,           částka chybí
#     2026-02-11,Lidl,jídlo,-1 120       mezera v čísle
#     2026-03-25,Kino Aero,zábava,abc    nesmysl
#
# int("") ani int("abc") nepřevede a program by spadl. Tady se hodí try
# z první složky: převést, co jde, a ostatní ohlásit a přeskočit.


# Takhle vypadá funkce, která výpis načte a uklidí. Vrátí seznam
# slovníků, kde je castka už číslo:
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

print(len(vypis))               # 34
print(vypis[0]["castka"] + 100) # -312

# Co se v nacti_vypis děje:
#
# - replace(" ", "") z lekce 6 smaže mezery, a tak "-1 120" projde
#   jako -1120. Uklidit, co uklidit jde, je lepší než řádek zahodit.
# - int pod try buď projde, a řádek s číslem jde do seznamu, nebo
#   vyvolá ValueError. Pak se append neprovede a řádek se jen ohlásí.
# - Do try je dané jen to, co může spadnout na špatných datech.
#
# Data se načtou a uklidí jednou, na začátku. Zbytek programu už pracuje
# s čistým seznamem a nemusí řešit, jestli je částka text.
#
# V dalších souborech tahle funkce bude na začátku každého programu.
