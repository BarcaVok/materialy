# ---------------------------------------------
#  CSV: tabulka v textovém souboru
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Banky, e-shopy i úřady dávají data ke stažení jako CSV. Vedle tohohle
# programu leží vypis.csv, výpis z účtu za tři měsíce. Otevři si ho ve
# VS Code:
#
#     datum,popis,kategorie,castka
#     2026-01-02,Albert,jídlo,-412
#     2026-01-05,Nájem,bydlení,-14500
#     ...
#
# Je to obyčejný text. Každý řádek je jeden řádek tabulky, hodnoty
# odděluje čárka (CSV znamená comma-separated values) a první řádek
# říká, jak se sloupce jmenují. Výdaje jsou záporné, příjmy kladné.


# Rozdělit řádky podle čárek bys zvládla sama přes split. Jenže hodnota
# může čárku obsahovat a pak je v uvozovkách. Python má na CSV hotový
# modul csv a ten si s tím poradí:
import csv
from pathlib import Path

slozka = Path(__file__).parent

with open(slozka / "vypis.csv", encoding="utf-8", newline="") as soubor:
    radky = list(csv.DictReader(soubor))

# import csv načte celý modul. Jeho nástroje pak píšeš s tečkou:
# csv.DictReader. newline="" chce modul csv, aby správně poznal konce
# řádků. Ber ho jako součást receptu.


# DictReader udělá z každého řádku slovník. Klíče jsou názvy sloupců
# z prvního řádku. list z nich udělá seznam:
print(len(radky))           # 36
print(radky[0])
# {'datum': '2026-01-02', 'popis': 'Albert', 'kategorie': 'jídlo', 'castka': '-412'}

print(radky[0]["popis"])    # Albert
print(radky[1]["castka"])   # -14500

# Jedna hodnota ve výpisu čárku obsahuje, a tak je v uvozovkách:
#
#     2026-03-16,"Elektřina, vrácení přeplatku",příjem,2400
#
# split(",") by z ní udělal dvě hodnoty a řádek by měl o sloupec víc.
# DictReader uvozovky pozná a popis vrátí celý, bez uvozovek:
print(radky[29]["popis"])   # Elektřina, vrácení přeplatku

# Seznam slovníků znáš z lekce 9, byl to seznam záznamů. Všechno, co
# jsi s ním dělala, teď jde dělat se skutečnými daty:
for radek in radky[:3]:
    print(radek["datum"], radek["popis"])
# 2026-01-02 Albert
# 2026-01-05 Nájem
# 2026-01-06 Lítačka
