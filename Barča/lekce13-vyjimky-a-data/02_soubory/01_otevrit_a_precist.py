# ---------------------------------------------
#  Otevřít a přečíst soubor
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Vedle tohohle souboru leží textový soubor nakup.txt. Otevři si ho ve
# VS Code: je v něm nákupní seznam, co řádek, to položka.
#
# Python ho přečte takhle:
from pathlib import Path

cesta_k_tomuto_souboru = Path(__file__)
print(cesta_k_tomuto_souboru)

slozka = Path(__file__).parent

polozky = []
with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    for radek in soubor:
        polozky.append(radek.strip())

print(polozky)
    # obsah = soubor.read()
# print(obsah)
# print(type(obsah))
# rohlíky
# mléko
# máslo
# jablka
#
# Pod jablky je ještě jeden prázdný řádek. Proč, ukáže soubor
# 02_po_radcich.py.

# Řádek po řádku:
#
# - Path(__file__).parent je složka, ve které leží tenhle program.
#   slozka / "nakup.txt" je cesta k souboru v ní. Lomítko tu nedělí,
#   skládá cestu ze složky a jména souboru.
# - open soubor otevře a vrátí objekt souboru, stejně jako int vrací
#   číslo a input text. A ten objekt má svoje metody.
# - encoding="utf-8" říká, jak jsou v souboru zapsaná písmena. Bez něj
#   by se na Windows háčky a čárky přečetly špatně.
# - with uloží otevřený soubor do proměnné za as a provede odsazený
#   blok.
# - read vrátí celý obsah jako jeden text.
#
# (Ukazuje to obrázek cesta_k_souboru.png.)


# Soubor je jako lednička. Otevřeš ji, něco vyndáš nebo dáš dovnitř
# a zavřeš. Když ji necháš otevřenou, něco se zkazí. U souborů se může
# stát, že ho jiný program nemůže otevřít nebo že se zápis do něj
# neuloží celý.
#
# with soubor na konci odsazeného bloku zavře sám, i kdyby uvnitř
# program spadl. V cizím kódu potkáš i starší zápis, kde se soubor
# zavírá ručně metodou close:
#
#     soubor = open(slozka / "nakup.txt", encoding="utf-8")
#     obsah = soubor.read()
#     soubor.close()
#
# Na close se ale snadno zapomene. A když program mezi open a close
# spadne, na close nedojde vůbec. Proto soubory otevírej jen s with.
#
# Odsazený blok drž krátký: přečti nebo zapiš, co potřebuješ, a se
# zbytkem pracuj až pod ním. Co do proměnné uložíš v bloku, platí i pod
# ním, stejně jako u if nebo for. Zavře se jen soubor: soubor.read() by
# pod blokem skončilo chybou, obsah je ale obyčejný text a ten zůstane.


# Proč tak složitě, proč ne jen open("nakup.txt")? Python hledá soubor
# bez cesty ve složce, ze které program spustíš, ne ve složce, kde
# program leží. Ve VS Code máš otevřenou celou složku s materiály
# a tlačítko Run spouští programy z ní, ne ze složky lekce. Tam žádný
# nakup.txt není:
#
#     open("nakup.txt", encoding="utf-8")
#     FileNotFoundError: [Errno 2] No such file or directory: 'nakup.txt'
#
# Path(__file__).parent funguje, ať program spustíš odkudkoli. Ber ho
# jako recept: první řádky programu, který čte soubor ležící vedle něj.
#
# from pathlib import Path znáš ve tvaru from random import randrange:
# vezmi z modulu pathlib nástroj Path.
