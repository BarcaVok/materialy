# Cvičení 2 – Přepsání a super()
# Spusť soubor (Run). Program spadne. Oprav chyby jednu po druhé.

# Lučištnice je postava, která má navíc šípy. Program má vypsat:
#
#     Robin (životy: 100), šípy: 2
#     Robin střílí na postavu Šerif
#     Robin střílí na postavu Šerif
#     Robin nemá šípy.
#     Šerif (životy: 40)
#
#   V programu jsou tři chyby. Spusť ho, přečti hlášku, oprav jednu
#   chybu a spusť znovu.

class Postava:
    def __init__(self, jmeno, zivoty=100):
        self.jmeno = jmeno
        self.zivoty = zivoty

    def __str__(self):
        return f"{self.jmeno} (životy: {self.zivoty})"

    def zran(self, kolik):
        self.zivoty = max(0, self.zivoty - kolik)


class Lucistnice(postava):
    def __init__(self, jmeno, sipy):
        super().__init__()
        self.sipy = sipy

    def __str__(self):
        return f"{super().__str__()}, šípy: {self.sipy}"

    def vystrel(self, cil):
        if self.sip == 0:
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
