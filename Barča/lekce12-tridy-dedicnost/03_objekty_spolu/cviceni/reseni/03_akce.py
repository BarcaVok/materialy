# Řešení cvičení 3 – Objekty spolu
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Obchod zavádí akce. Polozka a Kosik jsou hotové z minulého cvičení,
# nic na nich neměň.
#
#    Napiš dva potomky třídy Polozka:
#    - AkcniPolozka má navíc slevu v procentech. Přepíše cena_celkem:
#      vezme cenu od rodiče (super) a sníží ji o slevu. Přepíše i __str__:
#      k textu rodiče přidá "(sleva 20 %)",
#    - TriZaDve: každý třetí kus je zdarma. Přepíše cena_celkem: platí
#      se jen kusy, které nejsou zdarma. Za text přidá "(3 za cenu 2)".
#
#    Sleva se počítá v celých korunách:
#    cena_bez_slevy * (100 - sleva) // 100.
#    Kolik kusů je zdarma, spočítáš jako kusu // 3.
#
#      rohlík: 4 ks po 3 Kč = 12 Kč
#      mléko: 2 ks po 25 Kč = 40 Kč (sleva 20 %)
#      jogurt: 7 ks po 15 Kč = 75 Kč (3 za cenu 2)
#      máslo: 1 ks po 60 Kč = 60 Kč
#      Celkem: 187 Kč
#
#    Všimni si, že v řádku s mlékem je už zlevněná cena, i když
#    Polozka.__str__ nepřepisuješ celý. Proč? A musela jsi měnit Kosik?

class Polozka:
    def __init__(self, nazev, cena, kusu=1):
        self.nazev = nazev
        self.cena = cena
        self.kusu = kusu

    def __str__(self):
        celkem = self.cena_celkem()
        return f"{self.nazev}: {self.kusu} ks po {self.cena} Kč = {celkem} Kč"

    def cena_celkem(self):
        return self.cena * self.kusu


class Kosik:
    def __init__(self):
        self.polozky = []

    def __str__(self):
        radky = []
        for polozka in self.polozky:
            radky.append(str(polozka))
        radky.append(f"Celkem: {self.celkem()} Kč")
        return "\n".join(radky)

    def pridej(self, polozka):
        self.polozky.append(polozka)

    def celkem(self):
        soucet = 0
        for polozka in self.polozky:
            soucet += polozka.cena_celkem()
        return soucet


class AkcniPolozka(Polozka):
    def __init__(self, nazev, cena, kusu, sleva):
        super().__init__(nazev, cena, kusu)
        self.sleva = sleva

    def __str__(self):
        return f"{super().__str__()} (sleva {self.sleva} %)"

    def cena_celkem(self):
        return super().cena_celkem() * (100 - self.sleva) // 100


class TriZaDve(Polozka):
    def __str__(self):
        return f"{super().__str__()} (3 za cenu 2)"

    def cena_celkem(self):
        zdarma = self.kusu // 3
        return (self.kusu - zdarma) * self.cena


kosik = Kosik()
kosik.pridej(Polozka("rohlík", 3, 4))
kosik.pridej(AkcniPolozka("mléko", 25, 2, 20))
kosik.pridej(TriZaDve("jogurt", 15, 7))
kosik.pridej(Polozka("máslo", 60))
print(kosik)

# Polozka.__str__ volá self.cena_celkem(). U akční položky je self
# akční položka, a tak Python najde cena_celkem v AkcniPolozka. Proto
# je v textu zlevněná cena a potomek k němu jen přidá závorku.
#
# Kosik se nezměnil vůbec. Ptá se každé položky na cena_celkem()
# a každá odpoví po svém. Obchod může zítra přidat další druh akce
# a košík o tom nemusí vědět.
