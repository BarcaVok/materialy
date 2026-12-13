# ---------------------------------------------
#  with: soubor se zavře sám
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Soubor je jako lednička. Otevřeš ji, něco vyndáš nebo dáš dovnitř
# a zavřeš. Když ji necháš otevřenou, něco se zkazí. U souborů se může
# stát, že ho jiný program nemůže otevřít nebo že se zápis do něj
# neuloží celý.
#
# Na close se ale snadno zapomene. A když program mezi open a close
# spadne, na close nedojde vůbec. Proto se soubory otevírají s with:
from pathlib import Path

slozka = Path(__file__).parent

with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    obsah = soubor.read()

print(obsah)
# rohlíky
# mléko
# máslo
# jablka
#

# with otevře soubor a uloží ho do proměnné za as. Pak provede
# odsazený blok. Na jeho konci soubor zavře, i kdyby uvnitř program
# spadl.
#
# Odsazený blok drž krátký: přečti nebo zapiš, co potřebuješ, a se
# zbytkem pracuj až pod ním.
#
# with, stejně jako if nebo for, nevytváří vlastní proměnné. Co do
# proměnné uložíš v odsazeném bloku, platí i pod ním. Zavře se jen
# soubor: soubor.read() by pod blokem skončilo chybou, obsah je ale
# obyčejný text a ten zůstane.
#
# Od teď soubory otevírej jen s with.
