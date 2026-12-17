# ---------------------------------------------
#  Metoda a druhý objekt
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Metoda může dostat v parametru i jiný objekt. Převod peněz potřebuje
# dva účty: ten, ze kterého peníze odcházejí (self), a ten, na který
# přicházejí (komu):
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        return True

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        return True

    def preved(self, komu, castka):
        if not self.vyber(castka):
            return False
        komu.vloz(castka)
        return True


anna = Ucet("Anna", 1000)
petra = Ucet("Petra")

anna.preved(petra, 400)
anna.vypis()            # Anna: 600 Kč
petra.vypis()           # Petra: 400 Kč

# Při anna.preved(petra, 400) je uvnitř metody self anna a komu petra.
#
# self.vyber(castka) vybere peníze z Annina účtu. Uvnitř vyber je self
# zase anna, protože anna je před tečkou.
#
# komu.vloz(castka) vloží peníze na Petřin účet. Uvnitř vloz je self
# petra, protože před tečkou je teď komu, a to je petra.


# preved žádná vlastní pravidla nemá. Použije vyber a ten je ohlídá:
if not anna.preved(petra, 5000):
    print("Převod se nepovedl.")        # Převod se nepovedl.
if not anna.preved(petra, -100):
    print("Převod se nepovedl.")        # Převod se nepovedl.

anna.vypis()            # Anna: 600 Kč
petra.vypis()           # Petra: 400 Kč

# Kdyby preved odečítal napřímo self.zustatek -= castka, musel by
# pravidla hlídat znovu sám. Takhle stačí, že je hlídá vyber.
