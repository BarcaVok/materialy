# ---------------------------------------------
#  Slovník, nebo třída?
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Teď, když umíš obojí: kdy stačí slovník a kdy se vyplatí třída?
#
# Slovník stačí, když jsou to jen data, se kterými se nic zvláštního
# neděje. Záznam o hostovi z lekce 9 se jen přečte a vypíše:
host = {"jmeno": "Anna", "vek": 34, "darek": "dort"}
print(f"{host['jmeno']} přinese {host['darek']}.")     # Anna přinese dort.

# Třída se vyplatí, když:
#
# - k datům patří pravidla, která musí platit vždycky (účet nejde
#   do mínusu),
# - s daty pracuje víc funkcí a všechny dostávají ten samý slovník
#   jako první parametr (kino z lekce 10),
# - chceš, aby každý objekt měl všechny údaje od začátku.
#
# Hranice není ostrá. Začít slovníkem a předělat ho na třídu, až
# začne přibývat funkcí, je úplně v pořádku.


# Na závěr ještě jeden druh účtu. Spořicí účet umí všechno, co běžný,
# a navíc mu banka připisuje úrok:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        return True


class SporiciUcet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        return True

    def pripis_urok(self):
        self.zustatek += self.zustatek * 2 // 100


sporeni = SporiciUcet("Anna", 10000)
sporeni.pripis_urok()
print(sporeni)              # Účet Anna: 10200 Kč

# Funguje to. Jenže SporiciUcet je skoro celý opsaný z Ucet, nové je
# jen pripis_urok. Až budeš chtít změnit pravidlo pro vklad, musíš to
# udělat na dvou místech, a to je přesně ta potíž, kvůli které třídy
# vznikly. Jak napsat třídu, která převezme všechno od jiné a jen něco
# přidá, ukáže příští lekce.
