# Řešení bonusu 1 – Třídy v praxi
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Kočka má devět životů. Napiš třídu Kocka:
#    - __init__ dostane jméno, životů je na začátku 9,
#    - metoda je_ziva vrátí True, když má kočka aspoň jeden život,
#    - metoda zamnoukej vypíše jméno a "Mňau!". Mrtvá kočka nemňouká,
#    - metoda uber_zivot ubere jeden život. Mrtvé kočce už nic neubere
#      a napíše "Mrtvou kočku už nic nebolí.",
#    - metoda snez dostane jídlo. Ryba vrátí jeden život, ale nikdy víc
#      než 9 a mrtvé kočce ne. Jiné jídlo životy nemění,
#    - __str__ vrátí jméno a počet životů, u mrtvé kočky "Micka (mrtvá)".
#
#    Vyzkoušej to:
#
#      Micka: Mňau!
#      Micka: 9 životů
#      Micka: 7 životů
#      Micka: 8 životů
#      Micka: 8 životů
#      Micka (mrtvá)
#      Mrtvou kočku už nic nebolí.
#
#    Kočka zamňoukala, ubraly se dva životy, ryba jeden vrátila, myš nic.
#    Pak kočka osmkrát přišla o život a umřela. Další rána už nic
#    neubrala a mňoukat se mrtvá kočka nepokusila.

MAX_ZIVOTU = 9


class Kocka:
    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.zivoty = MAX_ZIVOTU

    def __str__(self):
        if not self.je_ziva():
            return f"{self.jmeno} (mrtvá)"
        return f"{self.jmeno}: {self.zivoty} životů"

    def je_ziva(self):
        return self.zivoty > 0

    def zamnoukej(self):
        if self.je_ziva():
            print(f"{self.jmeno}: Mňau!")

    def uber_zivot(self):
        if self.je_ziva():
            self.zivoty -= 1
        else:
            print("Mrtvou kočku už nic nebolí.")

    def snez(self, jidlo):
        if jidlo == "ryba" and self.je_ziva() and self.zivoty < MAX_ZIVOTU:
            self.zivoty += 1


micka = Kocka("Micka")
micka.zamnoukej()
print(micka)

micka.uber_zivot()
micka.uber_zivot()
print(micka)

micka.snez("ryba")
print(micka)

micka.snez("myš")
print(micka)

for i in range(8):
    micka.uber_zivot()
print(micka)

micka.uber_zivot()
micka.zamnoukej()
