# Řešení bonusu 1 – CSV
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Opakování tříd z lekcí 11 a 12. Zadání je volnější, postup je na
#    tobě.
#
#    Funkce nacti_vypis dělá dvě věci najednou. Část je stejná pro každý
#    CSV soubor: otevřít ho, projít řádky, rozbité ohlásit a přeskočit.
#    A část platí jen pro výpis: převést částku na číslo. Obecnou část
#    jde dát do rodiče a tu, čím se data liší, do potomka.
#
#    Níž je hotový rodič CteckaCSV. Metoda nacti předá každý řádek metodě
#    uklid a podle výsledku:
#    - uklid vrátí řádek: přidá se do výsledku,
#    - uklid vrátí None: řádek se tiše vynechá („tenhle nechci“),
#    - uklid vyvolá ValueError: řádek se ohlásí a přeskočí („tenhle
#      nedává smysl“).
#    Sám rodič neuklízí nic, řádek vrátí, jak je. Třída nemá __init__,
#    protože žádná vlastní data nepotřebuje. Objekt vytvoříš bez
#    argumentů: CteckaCSV().nacti(cesta).
#
#    1. Napiš potomka CteckaVypisu, který přepíše jen uklid: převede
#       částku na číslo a rozbitou částku odmítne raise ValueError.
#       Hlášku chyby rodič vypíše za slovo Přeskakuji, tak do ní dej
#       datum, popis a částku. Ověř, že výsledek je stejný jako
#       u nacti_vypis:
#
#         Přeskakuji 2026-01-30 Albert: ''
#         Přeskakuji 2026-03-25 Kino Aero: 'abc'
#         34
#
#    2. Vymysli dalšího potomka podle sebe a polož s ním datům otázku.
#       Třeba čtečku jen výdajů (u příjmu vrátí None), nebo čtečku, která
#       ke každému řádku přidá klíč "mesic" (datum[:7]). Převod částky
#       nepiš znovu: zavolej super().uklid(radek).
#
#    Proč to funguje: nacti je jen v rodiči, ale volá self.uklid. Python
#    hledá metodu od třídy objektu, jako v lekci 12, a tak se zavolá
#    uklid z potomka.

import csv
from pathlib import Path

slozka = Path(__file__).parent


class CteckaCSV:
    def nacti(self, cesta):
        with open(cesta, encoding="utf-8", newline="") as soubor:
            radky = list(csv.DictReader(soubor))

        vysledek = []
        for radek in radky:
            try:
                uklizeny = self.uklid(radek)
            except ValueError as chyba:
                print(f"Přeskakuji {chyba}")
                continue
            if uklizeny is not None:
                vysledek.append(uklizeny)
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


vypis = CteckaVypisu().nacti(slozka / "vypis.csv")
print(len(vypis))
# Přeskakuji 2026-01-30 Albert: ''
# Přeskakuji 2026-03-25 Kino Aero: 'abc'
# 34


# Druhý potomek, jedna z možností: jen výdaje, kladně a s měsícem.
class CteckaVydaju(CteckaVypisu):
    def uklid(self, radek):
        radek = super().uklid(radek)
        if radek["castka"] > 0:
            return None
        radek["castka"] = -radek["castka"]
        radek["mesic"] = radek["datum"][:7]
        return radek


# Otázka: kolik se utratilo v každém měsíci?
vydaje = CteckaVydaju().nacti(slozka / "vypis.csv")

po_mesicich = {}
for radek in vydaje:
    mesic = radek["mesic"]
    po_mesicich[mesic] = po_mesicich.get(mesic, 0) + radek["castka"]

for mesic, soucet in po_mesicich.items():
    print(f"{mesic}: {soucet} Kč")
# 2026-01: 20244 Kč
# 2026-02: 21327 Kč
# 2026-03: 22270 Kč

# Díky čtečce program neřeší znaménka ani datum. Když rodičův uklid
# vyvolá ValueError, super().uklid ho nechytá. Chyba proletí ven až do
# nacti a ta řádek přeskočí, takže o chyby se stará pořád jedno místo.
