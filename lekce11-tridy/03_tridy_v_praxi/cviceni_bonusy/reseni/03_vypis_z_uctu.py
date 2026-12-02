# Řešení bonusu 3 – Třídy v praxi
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Banka posílá výpis z účtu. Napiš třídu Ucet, která si pamatuje
#    každý pohyb:
#    - __init__ dostane majitele, zůstatek je 0 a pohyby prázdný seznam,
#    - vloz a vyber hlídají pravidla jako v souboru
#      02_pravidla_v_metodach.py a vrací True nebo False. Každý povedený
#      pohyb přidají do seznamu: vklad jako kladné číslo, výběr jako
#      záporné. Nepovedený pohyb se do výpisu nezapíše,
#    - __str__ vrátí celý výpis: nadpis, pohyby a zůstatek.
#
#      Výběr se nepovedl.
#      Výpis účtu Anna
#        +1000 Kč
#        -300 Kč
#        +50 Kč
#      Zůstatek: 750 Kč
#
#    Anna vloží 1000, vybere 300, zkusí vybrat 5000 a vloží 50.
#
#    Znaménko + před kladným číslem vypíše f-string, když za číslo
#    napíšeš :+. Třeba f"{castka:+}" vypíše +1000 i -300.


class Ucet:
    def __init__(self, majitel):
        self.majitel = majitel
        self.zustatek = 0
        self.pohyby = []

    def __str__(self):
        radky = [f"Výpis účtu {self.majitel}"]
        for castka in self.pohyby:
            radky.append(f"  {castka:+} Kč")
        radky.append(f"Zůstatek: {self.zustatek} Kč")
        return "\n".join(radky)

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vloz(self, castka):
        if castka <= 0:
            return False
        self.zustatek += castka
        self.pohyby.append(castka)
        return True

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        self.pohyby.append(-castka)
        return True


anna = Ucet("Anna")
anna.vloz(1000)
anna.vyber(300)
if not anna.vyber(5000):
    print("Výběr se nepovedl.")
anna.vloz(50)
print(anna)
