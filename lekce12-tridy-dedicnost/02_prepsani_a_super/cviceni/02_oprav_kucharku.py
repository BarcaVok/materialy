# Cvičení 2 – Přepsání a super()
# Spusť soubor (Run). Program spadne. Oprav chyby jednu po druhé.

# Kuchařka je osoba, která má navíc uvařené porce. Program má vypsat:
#
#     Pavla (energie: 100), porce: 2
#     Pavla vaří, porci dostane Ema
#     Pavla vaří, porci dostane Ema
#     Pavla už nemá porce.
#     Ema (energie: 90)
#
#   V programu jsou tři chyby. Spusť ho, přečti hlášku, oprav jednu
#   chybu a spusť znovu.

class Osoba:
    def __init__(self, jmeno, energie=100):
        self.jmeno = jmeno
        self.energie = energie

    def __str__(self):
        return f"{self.jmeno} (energie: {self.energie})"

    def posilni(self, kolik):
        self.energie = min(100, self.energie + kolik)


class Kucharka(osoba):
    def __init__(self, jmeno, porce):
        super().__init__()
        self.porce = porce

    def __str__(self):
        return f"{super().__str__()}, porce: {self.porce}"

    def uvar(self, cil):
        if self.porc == 0:
            print(f"{self.jmeno} už nemá porce.")
        else:
            print(f"{self.jmeno} vaří, porci dostane {cil.jmeno}")
            self.porce -= 1
            cil.posilni(30)


pavla = Kucharka("Pavla", 2)
ema = Osoba("Ema", 30)

print(pavla)
pavla.uvar(ema)
pavla.uvar(ema)
pavla.uvar(ema)
print(ema)
