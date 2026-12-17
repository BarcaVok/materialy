# ---------------------------------------------
#  Zapouzdření: sál v kině
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# V lekci 10 jsi psala kino: sál jako seznam seznamů a vedle něj
# funkce, které ho všechny dostávaly jako první parametr. Přesně to je
# signál pro třídu. Tady je sál jako třída:
class Sal:
    def __init__(self, rady, mist):
        self.mista = []
        for i in range(rady):
            rada = []
            for j in range(mist):
                rada.append(None)
            self.mista.append(rada)

    def je_volno(self, rada, misto):
        return self.mista[rada - 1][misto - 1] is None

    def rezervuj(self, rada, misto, jmeno):
        if not self.je_volno(rada, misto):
            return False
        self.mista[rada - 1][misto - 1] = jmeno
        return True

    def zrus(self, rada, misto):
        if self.je_volno(rada, misto):
            return False
        self.mista[rada - 1][misto - 1] = None
        return True


# A takhle ho používá pokladna:
def predstaveni(sal):
    sal.rezervuj(2, 3, "Anna")
    if not sal.rezervuj(2, 3, "Petra"):
        print("Řada 2, místo 3 je obsazené.")
    sal.zrus(2, 3)
    print(sal.je_volno(2, 3))


predstaveni(Sal(3, 5))
# Řada 2, místo 3 je obsazené.
# True


# Podívej se na funkci predstaveni. Mluví o řadách, místech a jménech,
# tak jak o nich mluví pokladní. Nikde v ní není seznam seznamů, None
# ani [rada - 1][misto - 1]. Jak sál vypadá uvnitř, ví jen třída.
#
# Tomu se říká zapouzdření. Znáš ho z funkcí: len("Anna") používáš
# a nemusíš vědět, jak len počítá. Funkce je černá skříňka, zajímá tě,
# co do ní dáš a co dostaneš. Třída je černá skříňka pro data i pro
# funkce, které s nimi pracují. V lekci 10 sis řekla, ať převod na
# indexy děláš na jednom místě. Třída je přesně to místo.


# Výhoda se ukáže, když se vnitřek změní. Sál jde ukládat i jinak:
# do slovníku, kde klíč je n-tice (řada, místo), jako ve skupinách
# v lekci 9. Ve slovníku jsou jen obsazená místa:
class Sal:
    def __init__(self, rady, mist):
        self.rezervace = {}

    def je_volno(self, rada, misto):
        return (rada, misto) not in self.rezervace

    def rezervuj(self, rada, misto, jmeno):
        if not self.je_volno(rada, misto):
            return False
        self.rezervace[(rada, misto)] = jmeno
        return True

    def zrus(self, rada, misto):
        if self.je_volno(rada, misto):
            return False
        self.rezervace.pop((rada, misto))
        return True


predstaveni(Sal(3, 5))
# Řada 2, místo 3 je obsazené.
# True

# Vnitřek třídy je úplně jiný, ale funkce predstaveni se nezměnila ani
# o písmenko. Kdo sál používá, pracuje jen s jeho metodami. Proto jde
# vnitřek třídy přepsat, aniž by se rozbil zbytek programu.
#
# (Ukazuje to obrázek zapouzdreni.png.)
#
# Druhá verze je zjednodušená: nehlídá, jestli řada a místo v sále
# vůbec existují, a rady ani mist si neukládá.
