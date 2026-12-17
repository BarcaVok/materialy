
class Zviratko:
    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.pocet_zivotu = 9
        self.hlad = 100
        print("Tvořím nové zvířátko "+self.jmeno)
 
    def snez(self, jidlo):
        self.hlad = self.hlad - 10
        print (jidlo+ " mi moc chutná, Výsledný hlad " + str(self.hlad))
        
    def vydej_zvuk(self, zprava):
        print(self.jmeno + " říká: " +zprava)
        
class Kotatko(Zviratko):
        
    def vrn(self):
        print("Vrrrrrrrrrrnnnn")
    



mikes = Kotatko("Mikeš")
lira = Kotatko("Lira")


mikes.vydej_zvuk("Mám hlad!")
mikes.snez("Myš")
mikes.snez("Mléko")


class Stenatko(Zviratko):
    def vrc(self):
        print("Vrrrrrrrrrrnnnn")
        
rex = Stenatko("Rex")

rex.vydej_zvuk("Mám taky hlad!")

#dědičnost