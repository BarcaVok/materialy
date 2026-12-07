# Řešení cvičení 1 – Dědičnost
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Každá osoba má jméno a energii. Může se unavit i posílit (nejvýš na
# 100 energie) a umí říct, jestli má ještě sílu.
# Třída Osoba je hotová, nic na ní neměň.
#
# Napiš dva potomky třídy Osoba:
#    - Trenerka má metodu potrap, která dostane jinou osobu (cil).
#      Vypíše, kdo trénuje a kdo cvičí, a cíli ubere 20 energie jeho
#      metodou unav,
#    - Kucharka má metodu uvar, která dostane osobu (cil). Vypíše, kdo
#      vaří a kdo dostane porci, a cíli přidá 15 energie jeho metodou
#      posilni.
#
#    Pak vytvoř trenérku Hanu a kuchařku Pavlu a zahraj tohle:
#    Hana dvakrát potrápí Pavlu, Pavla uvaří sama sobě a pak ji Hana
#    trápí, dokud má Pavla sílu. Nakonec obě vypiš.
#
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla
#      Pavla vaří, porci dostane Pavla
#      Pavla (energie: 75)
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla
#      Hana trénuje, cvičí Pavla
#      Hana (energie: 100)
#      Pavla (energie: 0)

class Osoba:
    def __init__(self, jmeno, energie=100):
        self.jmeno = jmeno
        self.energie = energie

    def __str__(self):
        return f"{self.jmeno} (energie: {self.energie})"

    def ma_silu(self):
        return self.energie > 0

    def unav(self, kolik):
        self.energie = max(0, self.energie - kolik)

    def posilni(self, kolik):
        self.energie = min(100, self.energie + kolik)


class Trenerka(Osoba):
    def potrap(self, cil):
        print(f"{self.jmeno} trénuje, cvičí {cil.jmeno}")
        cil.unav(20)


class Kucharka(Osoba):
    def uvar(self, cil):
        print(f"{self.jmeno} vaří, porci dostane {cil.jmeno}")
        cil.posilni(15)


# Osoba je hotová, potomci k ní jen něco přidají. potrap a uvar
# dostanou druhý objekt, stejně jako preved u účtu v minulé lekci,
# a mění ho jeho vlastními metodami unav a posilni.
hana = Trenerka("Hana")
pavla = Kucharka("Pavla")

hana.potrap(pavla)
hana.potrap(pavla)
# Kuchařka může uvařit i sama sobě. self i cil jsou pak tentýž objekt.
pavla.uvar(pavla)
print(pavla)

while pavla.ma_silu():
    hana.potrap(pavla)

print(hana)
print(pavla)
