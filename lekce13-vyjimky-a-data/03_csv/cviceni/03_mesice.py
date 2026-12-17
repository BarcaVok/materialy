# Cvičení 3 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv, stejný výpis jako ve výkladu. Funkce
#    nacti_vypis je hotová a dva řádky o přeskočených částkách vypíše
#    sama. Výdaje jsou záporné, příjmy kladné.
#
#    Kolik šlo každý měsíc za výdaje a kolik průměrně stál jeden výdaj?
#    Udělej si dva slovníky s klíčem měsíc: součet výdajů a jejich
#    počet. Měsíc je datum[:7], výřez z lekce 6. Průměr vypiš zaokrouhlený
#    na celé koruny:
#
#      2026-01: 9 výdajů, celkem 20244 Kč, průměrně 2249 Kč
#      2026-02: 10 výdajů, celkem 21327 Kč, průměrně 2133 Kč
#      2026-03: 11 výdajů, celkem 22270 Kč, průměrně 2025 Kč
#
#    Průměr přes dva tisíce za jeden výdaj je hodně. Proč tak vysoký?
#    Odpověz komentářem.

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
