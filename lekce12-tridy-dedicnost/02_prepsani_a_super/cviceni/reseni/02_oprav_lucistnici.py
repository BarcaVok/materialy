# Řešení cvičení 2 – Přepsání a super()
# Opravený program. Pod ním jsou všechny tři chyby popořadě.

class Postava:
    def __init__(self, jmeno, zivoty=100):
        self.jmeno = jmeno
        self.zivoty = zivoty

    def __str__(self):
        return f"{self.jmeno} (životy: {self.zivoty})"

    def zran(self, kolik):
        self.zivoty = max(0, self.zivoty - kolik)


class Lucistnice(Postava):
    def __init__(self, jmeno, sipy):
        super().__init__(jmeno)
        self.sipy = sipy

    def __str__(self):
        return f"{super().__str__()}, šípy: {self.sipy}"

    def vystrel(self, cil):
        if self.sipy == 0:
            print(f"{self.jmeno} nemá šípy.")
        else:
            print(f"{self.jmeno} střílí na postavu {cil.jmeno}")
            self.sipy -= 1
            cil.zran(30)


robin = Lucistnice("Robin", 2)
serif = Postava("Šerif")

print(robin)
robin.vystrel(serif)
robin.vystrel(serif)
robin.vystrel(serif)
print(serif)


# 1. Rodič s malým písmenem, postava místo Postava:
#
#        NameError: name 'postava' is not defined. Did you mean: 'Postava'?
#
#    Spadne to hned u class, ještě než se vytvoří první objekt. Rodič
#    v závorce musí být napsaný přesně jako jeho třída.
#
# 2. super().__init__() bez jména:
#
#        TypeError: Postava.__init__() missing 1 required positional argument: 'jmeno'
#
#    __init__ rodiče potřebuje jméno, a tak mu ho potomek musí předat.
#    Životy předávat nemusí, mají výchozí hodnotu 100.
#
# 3. Překlep self.sip místo self.sipy:
#
#        AttributeError: 'Lucistnice' object has no attribute 'sip'. Did you mean: 'sipy'?
#
#    __init__ nastavil atribut sipy, metoda se ptala na sip.
