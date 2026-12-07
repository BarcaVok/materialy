# Řešení cvičení 2 – Přepsání a super()
# Opravený program. Pod ním jsou všechny tři chyby popořadě.

class Osoba:
    def __init__(self, jmeno, energie=100):
        self.jmeno = jmeno
        self.energie = energie

    def __str__(self):
        return f"{self.jmeno} (energie: {self.energie})"

    def posilni(self, kolik):
        self.energie = min(100, self.energie + kolik)


class Kucharka(Osoba):
    def __init__(self, jmeno, porce):
        super().__init__(jmeno)
        self.porce = porce

    def __str__(self):
        return f"{super().__str__()}, porce: {self.porce}"

    def uvar(self, cil):
        if self.porce == 0:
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


# 1. Rodič s malým písmenem, osoba místo Osoba:
#
#        NameError: name 'osoba' is not defined. Did you mean: 'Osoba'?
#
#    Spadne to hned u class, ještě než se vytvoří první objekt. Rodič
#    v závorce musí být napsaný přesně jako jeho třída.
#
# 2. super().__init__() bez jména:
#
#        TypeError: Osoba.__init__() missing 1 required positional argument: 'jmeno'
#
#    __init__ rodiče potřebuje jméno, a tak mu ho potomek musí předat.
#    Energii předávat nemusí, má výchozí hodnotu 100.
#
# 3. Překlep self.porc místo self.porce:
#
#        AttributeError: 'Kucharka' object has no attribute 'porc'. Did you mean: 'porce'?
#
#    __init__ nastavil atribut porce, metoda se ptala na porc.
