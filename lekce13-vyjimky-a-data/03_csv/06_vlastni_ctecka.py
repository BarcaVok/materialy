# ---------------------------------------------
#  Vlastní čtečka CSV
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

import csv
from pathlib import Path

slozka = Path(__file__).parent

# Funkce nacti_vypis dělá dvě věci najednou. Část je stejná pro každý
# CSV soubor: otevřít ho, projít řádky, špatné ohlásit a přeskočit.
# A část platí jen pro výpis: převést částku na číslo.
#
# Kdybys měla CSV s jinými daty, třeba seznam knížek, napsala bys celou
# funkci znovu a změnila v ní dva řádky. Z lekce 12 víš, jak se tomu
# vyhnout: obecnou část dát do rodiče a jen to, čím se data liší, do
# potomka.


# Rodič umí přečíst jakýkoli CSV soubor. Každý řádek předá metodě uklid
# a ta ho vrátí uklizený. S řádkem pak můžou nastat tři věci:
#
# - uklid vrátí řádek: přidá se do výsledku,
# - uklid vrátí None: řádek se tiše vynechá, třeba protože o něj nestojíš,
# - uklid vyvolá ValueError: řádek je rozbitý, nacti ho ohlásí
#   a přeskočí.
#
# Je to stejné pravidlo jako u False a raise v první složce: None je
# „tenhle nechci“, ValueError „tenhle nedává smysl“. Sám rodič nic
# neuklízí, řádek vrátí, jak je:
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


# Třída nemá __init__, protože čtečka žádná vlastní data nepotřebuje.
# Objekt pak vytvoříš bez argumentů, CteckaCSV(), a rovnou zavoláš
# jeho metodu. Rodič sám funguje, jen jsou všechny hodnoty text:
radky = CteckaCSV().nacti(slozka / "vypis.csv")
print(radky[0]["castka"], type(radky[0]["castka"]))     # -412 <class 'str'>


# Potomek ví, jak vypadá výpis. Přepíše jen uklid:
class CteckaVypisu(CteckaCSV):
    def uklid(self, radek):
        text = radek["castka"].replace(" ", "")
        try:
            radek["castka"] = int(text)
        except ValueError:
            raise ValueError(f"{radek['datum']} {radek['popis']}: '{radek['castka']}'")
        return radek


vypis = CteckaVypisu().nacti(slozka / "vypis.csv")
# Přeskakuji 2026-01-30 Albert: ''
# Přeskakuji 2026-03-25 Kino Aero: 'abc'

print(len(vypis))                   # 34
print(vypis[0]["castka"] + 100)     # -312

# Stejný výsledek jako funkce nacti_vypis.


# Jak to funguje? Metodu nacti má jen rodič. Ta volá self.uklid(radek)
# a Python hledá uklid od třídy objektu, jako v lekci 12. Objekt je
# CteckaVypisu, a tak se zavolá uklid z potomka, i když volání je
# napsané v rodiči. Stejně u dětského účtu převzaté vyber volalo
# přepsané muze_vybrat.
#
# Rodič se stará o soubor, cyklus a chyby. Potomek říká jen to, co je
# u jeho dat jiné. Pro seznam knížek by stačil další potomek s vlastním
# uklid, nacti by zůstalo stejné.
#
# A uklid jde rozšířit i dál: potomek CteckaVypisu by zavolal
# super().uklid(radek) a k uklizenému řádku něco přidal. To si
# vyzkoušíš ve cvičení.
