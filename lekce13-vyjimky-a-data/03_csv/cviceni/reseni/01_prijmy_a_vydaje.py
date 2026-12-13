# Řešení cvičení 1 – CSV
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Spočítej, kolik bylo příjmů a kolik výdajů, a kolik dohromady
#    dělají. Výdaje vypiš jako kladné číslo:
#
#      Příjmy: 4×, celkem 116400 Kč
#      Výdaje: 30×, celkem 63841 Kč
#
#    Pak najdi největší příjem a vypiš, odkud přišel:
#
#      Největší příjem: Výplata, 38000 Kč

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

pocet_prijmu = 0
prijmy = 0
pocet_vydaju = 0
vydaje = 0
for radek in vypis:
    if radek["castka"] > 0:
        pocet_prijmu += 1
        prijmy += radek["castka"]
    else:
        pocet_vydaju += 1
        vydaj = -radek["castka"]
        vydaje += vydaj

print(f"Příjmy: {pocet_prijmu}×, celkem {prijmy} Kč")
print(f"Výdaje: {pocet_vydaju}×, celkem {vydaje} Kč")

# Výplaty jsou tři stejné. Podmínka s > si nechá tu první.
nejvetsi = vypis[0]
for radek in vypis:
    if radek["castka"] > nejvetsi["castka"]:
        nejvetsi = radek

print(f"Největší příjem: {nejvetsi['popis']}, {nejvetsi['castka']} Kč")
