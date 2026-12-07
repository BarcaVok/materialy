# Bonus 2 – Objekty spolu
# Doplň kód pod zadání a soubor spusť (Run).

# Souboj dvou postav. Každá postava útočí jinak, ale souboj to nemusí
# vědět.
#
#    Třída Postava je hotová. Útok obyčejné postavy ubere 1 až 10
#    životů (randrange z lekce 4).
#
#    Napiš dva potomky. Každý přepíše jen metodu sila_utoku:
#    - Bojovnik útočí jako obyčejná postava, ale o 3 silněji,
#    - Kouzelnice útočí každým druhým útokem kouzlem za 15, jinak
#      nezraní vůbec. Kolikátý útok to je, si počítá v atributu.
#      Nezapomeň na super().__init__.
#
#    Pak napiš funkci souboj(prvni, druha). Postavy se střídají
#    v útoku, dokud jedna nepadne. Funkce vrátí vítězku. V souboji
#    nesmí být žádný isinstance ani if na druh postavy.
#
#      Xena útočí za 9. Morgana (životy: 41)
#      Morgana útočí za 0. Xena (životy: 50)
#      Xena útočí za 5. Morgana (životy: 36)
#      Morgana útočí za 15. Xena (životy: 35)
#      ...
#      Vyhrála Xena.
#
#    Čísla budou u tebe jiná, protože útok je náhodný. Obě postavy
#    začínají s 50 životy.

from random import randrange


class Postava:
    def __init__(self, jmeno, zivoty=50):
        self.jmeno = jmeno
        self.zivoty = zivoty

    def __str__(self):
        return f"{self.jmeno} (životy: {self.zivoty})"

    def je_ziva(self):
        return self.zivoty > 0

    def zran(self, kolik):
        self.zivoty = max(0, self.zivoty - kolik)

    def sila_utoku(self):
        return randrange(1, 11)

    def zautoc(self, cil):
        sila = self.sila_utoku()
        cil.zran(sila)
        print(f"{self.jmeno} útočí za {sila}. {cil}")
