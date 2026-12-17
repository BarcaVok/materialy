# Řešení cvičení 1 – Třída a instance
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Ke každému řádku dopiš do komentáře, jakou třídu podle tebe vypíše.
#    Pak soubor spusť a porovnej. Kde ses spletla, zjisti proč.
#    Některé názvy tříd jsi ještě neviděla. Zkus je odhadnout podle
#    toho, jakou hodnotu výraz vrátí.


class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek


anna = Ucet("Anna", 1000)

print(type("5"))                    # str – v uvozovkách je to text
print(type(5 / 2))                  # float – dělení vrací desetinné číslo
print(type(("Anna", 34)))           # tuple – n-tice
print(type("Anna Nová".split()))    # list – split vrací seznam
print(type("42".isdigit()))         # bool – True a False mají svou třídu
print(type(None))                   # NoneType – i None je objekt
print(type(anna))                   # __main__.Ucet – naše vlastní třída
print(type(anna.majitel))           # str – atribut je obyčejný text
print(type(anna.zustatek))          # int

# type ukazuje, co výraz vrací, ne co je v něm napsané. Proto je
# u split list.
#
# Objekt třídy Ucet drží v atributech zase objekty jiných tříd: text
# a číslo. Vlastní typ se skládá z typů, které už znáš.
