# ---------------------------------------------
#  Otevřít a přečíst soubor
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Vedle tohohle souboru leží textový soubor nakup.txt. Otevři si ho ve
# VS Code: je v něm nákupní seznam, co řádek, to položka.
#
# Python ho přečte takhle:
from pathlib import Path

slozka = Path(__file__).parent
soubor = open(slozka / "nakup.txt", encoding="utf-8")
obsah = soubor.read()
soubor.close()

print(obsah)
# rohlíky
# mléko
# máslo
# jablka
#
# Pod jablky je ještě jeden prázdný řádek. Proč, ukáže soubor
# 03_po_radcich.py.

# Řádek po řádku:
#
# - Path(__file__).parent je složka, ve které leží tenhle program.
#   slozka / "nakup.txt" je cesta k souboru v ní. Lomítko tu nedělí,
#   skládá cestu ze složky a jména souboru.
# - open soubor otevře. Vrátí objekt souboru, stejně jako int vrací
#   číslo a input text. A ten objekt má svoje metody.
# - encoding="utf-8" říká, jak jsou v souboru zapsaná písmena. Bez něj
#   by se na Windows háčky a čárky přečetly špatně.
# - read vrátí celý obsah jako jeden text.
# - close soubor zavře.


# Proč tak složitě, proč ne jen open("nakup.txt")? Python hledá soubor
# bez cesty ve složce, ze které program spustíš, ne ve složce, kde
# program leží. Ve VS Code máš otevřený celý repozitář a program se
# spouští z jeho kořene. Tam žádný nakup.txt není:
#
#     open("nakup.txt", encoding="utf-8")
#     FileNotFoundError: [Errno 2] No such file or directory: 'nakup.txt'
#
# Path(__file__).parent funguje, ať program spustíš odkudkoli. Ber ho
# jako recept: první dva řádky programu, který čte soubor ležící vedle
# něj.
#
# from pathlib import Path znáš ve tvaru from random import randrange:
# vezmi z modulu pathlib nástroj Path.
