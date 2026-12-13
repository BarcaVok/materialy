# Řešení cvičení 5 – CSV
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Vedle programu leží vypis.csv. Níž jsou třídy CteckaCSV
#    a CteckaVypisu ze souboru 06_vlastni_ctecka.py.
#
#    Napiš potomka CteckaVypisu jménem CteckaVydaju. Jeho uklid:
#    - nejdřív nechá řádek uklidit rodiče přes super().uklid(radek),
#    - u příjmu vrátí None, a tak ho nacti tiše vynechá. Příjem není
#      rozbitý řádek, jen o něj tahle čtečka nestojí,
#    - výdaji obrátí částku na kladnou a přidá klíč "mesic" se
#      začátkem data (datum[:7]).
#
#    Načti výdaje novou čtečkou a spočítej, kolik se utratilo v každém
#    měsíci. Díky čtečce už v programu neřešíš znaménka ani datum:
#
#      Přeskakuji 2026-01-30 Albert: ''
#      Přeskakuji 2026-03-25 Kino Aero: 'abc'
#      2026-01: 20244 Kč
#      2026-02: 21327 Kč
#      2026-03: 22270 Kč
#
#    Na čem záleží: v potomkovi nepiš znovu převod částky ani
#    otevírání souboru. To už umí rodiče.

import csv
from pathlib import Path

slozka = Path(__file__).parent


# Třídy ze souboru 06_vlastni_ctecka.py, hotové. Nic na nich neměň:
class CteckaCSV:
    def nacti(self, cesta):
        with open(cesta, encoding="utf-8", newline="") as soubor:
            radky = list(csv.DictReader(soubor))

        vysledek = []
        for radek in radky:
            try:
                uklizeny = self.uklid(radek)
                if uklizeny is not None:
                    vysledek.append(uklizeny)
            except ValueError as chyba:
                print(f"Přeskakuji {chyba}")
        return vysledek

    def uklid(self, radek):
        return radek


class CteckaVypisu(CteckaCSV):
    def uklid(self, radek):
        text = radek["castka"].replace(" ", "")
        try:
            radek["castka"] = int(text)
        except ValueError:
            raise ValueError(f"{radek['datum']} {radek['popis']}: '{radek['castka']}'")
        return radek


class CteckaVydaju(CteckaVypisu):
    def uklid(self, radek):
        radek = super().uklid(radek)
        if radek["castka"] > 0:
            return None
        radek["castka"] = -radek["castka"]
        radek["mesic"] = radek["datum"][:7]
        return radek


vydaje = CteckaVydaju().nacti(slozka / "vypis.csv")

po_mesicich = {}
for radek in vydaje:
    mesic = radek["mesic"]
    po_mesicich[mesic] = po_mesicich.get(mesic, 0) + radek["castka"]

for mesic, soucet in po_mesicich.items():
    print(f"{mesic}: {soucet} Kč")

# Když rodičův uklid vyvolá ValueError (částka "abc"), super().uklid
# ho nechytá, chyba proletí ven až do nacti a ta řádek přeskočí. Tak
# se o chyby stará pořád jen jedno místo.
