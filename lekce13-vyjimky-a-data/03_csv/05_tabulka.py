# ---------------------------------------------
#  Tabulka ve dvou rozměrech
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


# V minulém souboru byly skupiny jen podle kategorie. Jak se ale výdaje
# měnily měsíc od měsíce? Potřebuješ skupiny podle dvou věcí zároveň:
# měsíc a v něm kategorie.
#
# Měsíc je začátek data. Výřez z lekce 6 vezme prvních sedm znaků:
print(vypis[0]["datum"][:7])        # 2026-01


# Tabulka bude slovník slovníků. Klíč venku je měsíc, uvnitř kategorie:
#
#     {"2026-01": {"jídlo": 2969, "bydlení": 16400, ...},
#      "2026-02": {"jídlo": 3487, ...},
#      ...}
#
# Stavíš ji stejně jako jednoduchý slovník skupin. Jen když měsíc ještě
# v tabulce není, musíš mu nejdřív založit prázdný vnitřní slovník:
tabulka = {}
for radek in vypis:
    if radek["castka"] < 0:
        mesic = radek["datum"][:7]
        kategorie = radek["kategorie"]
        vydaj = -radek["castka"]

        if mesic not in tabulka:
            tabulka[mesic] = {}
        tabulka[mesic][kategorie] = tabulka[mesic].get(kategorie, 0) + vydaj

print(tabulka["2026-01"])
# {'jídlo': 2969, 'bydlení': 16400, 'doprava': 550, 'zábava': 325}
print(tabulka["2026-03"]["zábava"])     # 1695

# tabulka[mesic][kategorie] se čte zleva, jako sal[rada][misto] u sálu
# v kině z lekce 10: tabulka[mesic] je vnitřní slovník jednoho měsíce
# a [kategorie] v něm vybere jednu hodnotu.


# Vypsat ji jde dvěma cykly v sobě, jako seznam seznamů v lekci 10:
for mesic, kategorie_mesice in tabulka.items():
    print(mesic)
    for kategorie, soucet in kategorie_mesice.items():
        print(f"  {kategorie}: {soucet} Kč")
# 2026-01
#   jídlo: 2969 Kč
#   bydlení: 16400 Kč
#   doprava: 550 Kč
#   zábava: 325 Kč
# 2026-02
#   ...


# Z tabulky jde číst po řádcích (jeden měsíc) i po sloupcích (jedna
# kategorie ve všech měsících):
for mesic in tabulka:
    print(mesic, tabulka[mesic]["zábava"])
# 2026-01 325
# 2026-02 570
# 2026-03 1695

# Za zábavu šlo v březnu víc než pětkrát tolik co v lednu. Takové věci
# z jednoho dlouhého výpisu na první pohled nevyčteš, z tabulky ano.
