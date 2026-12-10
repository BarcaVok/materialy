# Řešení cvičení 2 – Dědičnost
# Správné odpovědi jsou u každého řádku, vysvětlení je pod programem.

class Vozidlo:
    def __init__(self, nazev):
        self.nazev = nazev
        self.najeto = 0

    def jed(self, km):
        self.najeto += km
        print(f"{self.nazev}: celkem {self.najeto} km")


class Auto(Vozidlo):
    def zatrub(self):
        print(f"{self.nazev}: Tú tú!")


class Kolo(Vozidlo):
    def zazvon(self):
        print(f"{self.nazev}: Crrr!")


fabia = Auto("Fabia")
favorit = Kolo("Favorit")

fabia.jed(100)                          # 1 Fabia: celkem 100 km
favorit.jed(20)                         # 2 Favorit: celkem 20 km
fabia.jed(50)                           # 3 Fabia: celkem 150 km
fabia.zatrub()                          # 4 Fabia: Tú tú!
favorit.zazvon()                        # 5 Favorit: Crrr!
print(isinstance(favorit, Vozidlo))     # 6 True
print(isinstance(favorit, Auto))        # 7 False
# favorit.zatrub()                      # 8 AttributeError


# 1–3: jed je napsaná jen ve Vozidlo, ale obě třídy ji zdědily. Každé
#      vozidlo má vlastní atribut najeto, a proto Fabia má po druhé
#      jízdě 150 km a Favorit pořád jen 20.
#
# 4–5: každý potomek má svou vlastní metodu.
#
# 6–7: kolo je druh vozidla, ale ne druh auta. Auto a Kolo jsou
#      sourozenci.
#
# 8:   AttributeError: 'Kolo' object has no attribute 'zatrub'
#      Python hledal v Kolo a pak ve Vozidlo. Do sourozence Auto se
#      nedívá.
