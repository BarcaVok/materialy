# Řešení cvičení 3 – Třída a instance
# Opravený program. Pod ním jsou všechny tři chyby popořadě.

class Kontakt:
    def __init__(self, jmeno, telefon):
        self.jmeno = jmeno
        self.telefon = telefon


anna = Kontakt("Anna Nová", "777 123 456")
print(anna.jmeno)
print(anna.telefon)

petra = Kontakt("Petra Malá", "603 987 654")
print(petra.jmeno)
print(petra.telefon)


# 1. _init_ s jedním podtržítkem:
#
#        TypeError: Kontakt() takes no arguments
#
#    _init_ je pro Python obyčejná metoda, sám ji nezavolá. Třída tak
#    žádný konstruktor nemá a nečeká žádné argumenty.
#
# 2. Chybělo self:
#
#        TypeError: Kontakt.__init__() takes 2 positional arguments but 3 were given
#
#    Ty jsi předala dva argumenty, ale Python přidal ještě nový objekt
#    za self. Konstruktor měl místo jen pro dva.
#
# 3. telefon = telefon bez self.:
#
#        AttributeError: 'Kontakt' object has no attribute 'telefon'
#
#    Řádek přiřadil parametr sám do sebe a do objektu nic neuložil.
#    Program spadl až při čtení, o čtyři řádky níž.
