# Cvičení 3 – Třída a instance
# Oprav kód a soubor spusť (Run).

# Třída Kontakt má v konstruktoru tři chyby. Spusť program, přečti
#    hlášku, oprav první chybu a spusť znovu. Tak dál, dokud nevypíše:
#
#      Anna Nová
#      777 123 456
#      Petra Malá
#      603 987 654

class Kontakt:
    def _init_(jmeno, telefon):
        self.jmeno = jmeno
        telefon = telefon


anna = Kontakt("Anna Nová", "777 123 456")
print(anna.jmeno)
print(anna.telefon)

petra = Kontakt("Petra Malá", "603 987 654")
print(petra.jmeno)
print(petra.telefon)
