# ---------------------------------------------
#  super(): co umí rodič, plus něco navíc
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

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


# Dětský účet z minulého souboru měl jednu vadu:
#
#     def muze_vybrat(self, castka):
#         return castka > 0 and castka <= self.zustatek and castka <= 500
#
# Začátek podmínky je opsaný z Ucet. Kdyby banka pravidlo v Ucet
# změnila, dětský účet by se to nedozvěděl. Je to zase ta samá
# duplicita, kvůli které dědičnost vznikla.
#
# Dětský účet ve skutečnosti chce: „všechno, co hlídá běžný účet,
# a k tomu limit“. Na metodu rodiče se potomek dostane přes super():
class DetskyUcet(Ucet):
    def muze_vybrat(self, castka):
        return super().muze_vybrat(castka) and castka <= 500


tomas = DetskyUcet("Tomáš", 2000)
print(tomas.muze_vybrat(300))       # True
print(tomas.muze_vybrat(800))       # False   přes limit
print(tomas.muze_vybrat(-50))       # False   to hlídá už Ucet

# super().muze_vybrat(castka) zavolá muze_vybrat z rodiče, a to pro
# ten samý objekt. self je v ní pořád tomas. Bez super() by
# self.muze_vybrat(castka) zavolala zase tu z DetskyUcet, tedy sama
# sebe, pořád dokola, až by program spadl s chybou RecursionError.


# Nejčastěji super() uvidíš v __init__. Spořicí účet potřebuje navíc
# úrokovou sazbu a dětský účet limit. Potomek proto napíše vlastní
# __init__. Ten ale přepíše rodičův, a o majitele a zůstatek by se
# nikdo nepostaral. Proto ho potomek zavolá přes super() a pak přidá
# svoje:
class SporiciUcet(Ucet):
    def __init__(self, majitel, zustatek=0, sazba=2):
        super().__init__(majitel, zustatek)
        self.sazba = sazba

    def __str__(self):
        return f"{super().__str__()}, úrok {self.sazba} %"

    def pripis_urok(self):
        self.zustatek += self.zustatek * self.sazba // 100


class DetskyUcet(Ucet):
    def __init__(self, majitel, zustatek=0, limit=500):
        super().__init__(majitel, zustatek)
        self.limit = limit

    def muze_vybrat(self, castka):
        return super().muze_vybrat(castka) and castka <= self.limit


sporeni = SporiciUcet("Anna", 10000, 3)
sporeni.pripis_urok()
print(sporeni)              # Účet Anna: 10300 Kč, úrok 3 %

tomas = DetskyUcet("Tomáš", 2000)
ema = DetskyUcet("Ema", 2000, 200)
print(tomas.vyber(300))     # True
print(ema.vyber(300))       # False   Ema má limit jen 200

# Co se stalo při SporiciUcet("Anna", 10000, 3)?
#
#   1. Python zavolal __init__ ze SporiciUcet, self je nový účet.
#   2. super().__init__("Anna", 10000) nastavil majitele a zůstatek
#      tak, jak to dělá každý účet.
#   3. Pak SporiciUcet přidal svůj atribut sazba.
#
# Do __str__ šlo super() taky. Spořicí účet vezme text, který vrací
# rodič, a jen k němu přidá úrok.


# super() se dá použít v kterékoli metodě. Pravidlo je pořád stejné:
#
# - potomek metodu nenapíše: použije se rodičova,
# - potomek ji napíše: použije se jeho a rodičova se nezavolá,
# - potomek ji napíše a uvnitř zavolá super(): udělá se obojí.
