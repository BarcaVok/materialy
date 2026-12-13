# Řešení cvičení 4 – CSV
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Postav tabulku výdajů měsíc → kategorie → součet jako v souboru
#    05_tabulka.py. Pak u každé kategorie spočítej, o kolik se výdaje
#    změnily mezi lednem a březnem, a najdi kategorii, která narostla
#    nejvíc:
#
#      jídlo: +376 Kč
#      bydlení: +0 Kč
#      doprava: +280 Kč
#      zábava: +1370 Kč
#      Nejvíc narostla zábava.
#
#    Znaménko + před číslem napíše f-string {rozdil:+}.

import csv
from pathlib import Path

slozka = Path(__file__).parent


# Funkce z lekce, hotová. Nic na ní neměň:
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

tabulka = {}
for radek in vypis:
    if radek["castka"] < 0:
        mesic = radek["datum"][:7]
        kategorie = radek["kategorie"]
        vydaj = -radek["castka"]
        if mesic not in tabulka:
            tabulka[mesic] = {}
        tabulka[mesic][kategorie] = tabulka[mesic].get(kategorie, 0) + vydaj

leden = tabulka["2026-01"]
brezen = tabulka["2026-03"]

nejvic_narostla = None
nejvetsi_rozdil = 0
for kategorie in leden:
    rozdil = brezen[kategorie] - leden[kategorie]
    print(f"{kategorie}: {rozdil:+} Kč")
    if rozdil > nejvetsi_rozdil:
        nejvic_narostla = kategorie
        nejvetsi_rozdil = rozdil

print(f"Nejvíc narostla {nejvic_narostla}.")

# brezen[kategorie] by spadl s KeyError, kdyby v březnu nějaká
# kategorie chyběla. Tady jsou všechny čtyři ve všech měsících. U jiných
# dat by se hodilo brezen.get(kategorie, 0).
