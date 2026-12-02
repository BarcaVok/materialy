# Cvičení 1 – Dědičnost
# Doplň kód pod zadání a soubor spusť (Run).

# Ve hře jsou postavy. Každá má jméno a životy, může být zraněná
# i uzdravená (nejvýš na 100 životů) a umí říct, jestli je ještě živá.
# Třída Postava je hotová, nic na ní neměň.
#
# Napiš dva potomky třídy Postava:
#    - Bojovnik má metodu zautoc, která dostane jinou postavu (cil).
#      Vypíše, kdo na koho útočí, a cíli ubere 20 životů jeho metodou
#      zran,
#    - Kouzelnice má metodu vylec, která dostane postavu (cil). Vypíše,
#      kdo koho léčí, a cíli přidá 15 životů jeho metodou uzdrav.
#
#    Pak vytvoř bojovnici Xenu a kouzelnici Morganu a zahraj tohle:
#    Xena dvakrát zaútočí na Morganu, Morgana vyléčí sama sebe a pak na
#    ni Xena útočí, dokud je Morgana živá. Nakonec obě postavy vypiš.
#
#      Xena útočí na postavu Morgana
#      Xena útočí na postavu Morgana
#      Morgana léčí postavu Morgana
#      Morgana (životy: 75)
#      Xena útočí na postavu Morgana
#      Xena útočí na postavu Morgana
#      Xena útočí na postavu Morgana
#      Xena útočí na postavu Morgana
#      Xena (životy: 100)
#      Morgana (životy: 0)

class Postava:
    def __init__(self, jmeno, zivoty=100):
        self.jmeno = jmeno
        self.zivoty = zivoty

    def __str__(self):
        return f"{self.jmeno} (životy: {self.zivoty})"

    def je_ziva(self):
        return self.zivoty > 0

    def zran(self, kolik):
        self.zivoty = max(0, self.zivoty - kolik)

    def uzdrav(self, kolik):
        self.zivoty = min(100, self.zivoty + kolik)
