# Řešení cvičení 3 – Dědičnost
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Škola eviduje studentky a lektorky. Někdo napsal obě třídy celé zvlášť,
# a tak je spousta kódu dvakrát.
#
#    Napiš třídu Osoba se vším, co mají Studentka a Lektorka společné.
#    Studentka a Lektorka pak budou dědit od třídy Osoba a nechají si
#    jen to, co mají jiné.
#
#    Program dole neměň. Po úpravě musí vypsat přesně to samé co teď:
#
#      Ema (ema@example.com)
#      Zpráva pro ema@example.com: Zítra odpadá hodina.
#      Ema odevzdala úkol 1.
#      Hana (hana@example.com)
#      Zpráva pro hana@example.com: Máš nové úkoly k opravě.
#      Hana opravila 2 úkoly.


class Osoba:
    def __init__(self, jmeno, email):
        self.jmeno = jmeno
        self.email = email

    def __str__(self):
        return f"{self.jmeno} ({self.email})"

    def posli_zpravu(self, text):
        print(f"Zpráva pro {self.email}: {text}")


class Studentka(Osoba):
    def odevzdej_ukol(self, cislo):
        print(f"{self.jmeno} odevzdala úkol {cislo}.")


class Lektorka(Osoba):
    def oprav_ukoly(self, kolik):
        print(f"{self.jmeno} opravila {kolik} úkoly.")


# Studentka a Lektorka nemají vlastní __init__. Python ho najde
# v rodiči Osoba, a tak Studentka("Ema", ...) funguje jako předtím.
# Kdyby škola chtěla posílat zprávy jinak, třeba s pozdravem, změní se
# jen metoda posli_zpravu v Osoba.

ema = Studentka("Ema", "ema@example.com")
hana = Lektorka("Hana", "hana@example.com")

print(ema)
ema.posli_zpravu("Zítra odpadá hodina.")
ema.odevzdej_ukol(1)

print(hana)
hana.posli_zpravu("Máš nové úkoly k opravě.")
hana.oprav_ukoly(2)
