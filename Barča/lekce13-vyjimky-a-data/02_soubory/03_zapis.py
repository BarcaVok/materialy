# ---------------------------------------------
#  Zápis do souboru
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

from pathlib import Path

slozka = Path(__file__).parent

# Do souboru zapisuješ, když ho otevřeš s mode="w" (write, zapsat).
# Psát do něj umíš: print má parametr file, a když mu dáš soubor,
# vypíše text do něj místo na obrazovku:
with open(slozka / "nakup_na_tri_dny.txt", mode="w", encoding="utf-8") as soubor:
    print("Nákup na tři dny", file=soubor)
    print("rohlíky", 3 * 4, "ks", file=soubor)
    print("mléko", 3, "l", file=soubor)

print("Hotovo, podívej se do složky.")     # Hotovo, podívej se do složky.

# Vedle programu teď leží soubor nakup_na_tri_dny.txt:
#
#     Nákup na tři dny
#     rohlíky 12 ks
#     mléko 3 l
#
# Pozor: mode="w" soubor nejdřív celý vymaže. Když už existuje, jeho
# obsah je pryč a Python se nezeptá. Spusť program dvakrát a soubor
# bude pořád stejný, ne dvakrát delší. Do souboru, na kterém ti záleží,
# zapisuj, až když víš, co děláš.


# Soubor jde zase přečíst, třeba hned v tomtéž programu:
with open(slozka / "nakup_na_tri_dny.txt", encoding="utf-8") as soubor:
    print(soubor.read())
# Nákup na tři dny
# rohlíky 12 ks
# mléko 3 l
#
