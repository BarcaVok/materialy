# Bonus 3 – CSV
# Doplň kód pod zadání a soubor spusť (Run).

# Vedle programu leží vypis.csv a funkce nacti_vypis je hotová, jako
#    v cvičeních.
#
#    Přehraj výpis na účet z lekce 11. Třída Ucet je níž, hotová.
#
#    Vytvoř účet s počátečním zůstatkem 15000 Kč a projdi výpis od
#    začátku: příjem vlož metodou vloz, výdaj vyber metodou vyber
#    (jako kladnou částku). Když výběr neprojde, vypiš ho. Nakonec
#    vypiš účet:
#
#      Neprošlo: 2026-01-06 Lítačka, 550 Kč
#      Neprošlo: 2026-01-09 Rohlik.cz, 1286 Kč
#      Neprošlo: 2026-01-12 Kino Aero, 180 Kč
#      Účet Já: 69575 Kč
#
#    Proč neprošly zrovna tyhle tři? Podívej se, kdy přišla výplata.
#    A proč je zůstatek jiný než 15000 + 52559?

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


class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        return True

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        return True


vypis = nacti_vypis(slozka / "vypis.csv")
