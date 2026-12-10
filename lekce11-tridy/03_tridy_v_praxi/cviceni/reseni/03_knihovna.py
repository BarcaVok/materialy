# Řešení cvičení 3 – Třídy v praxi
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Kniha pro malou knihovnu:
#    - __init__ dostane název a autora. Nová kniha není vypůjčená,
#    - metoda pujc knihu vypůjčí a vrátí True. Když už vypůjčená je,
#      nezmění nic a vrátí False,
#    - __str__ vrátí název a autora. U vypůjčené knihy přidá
#      " – vypůjčená".
#
#    Pak napiš funkci najdi, která dostane seznam knih a název a vrátí
#    knihu s tím názvem, nebo None.
#
#    V knihovně jsou Saturnin (Zdeněk Jirotka), Babička (Božena
#    Němcová) a Krakatit (Karel Čapek). Ptej se na název knihy, dokud
#    někdo nenapíše "konec". Najdi ji a zkus ji půjčit. Nakonec vypiš
#    všechny knihy:
#
#      Kterou knihu? Babička
#      Půjčeno.
#      Kterou knihu? babička
#      Tuhle knihu tu nemáme.
#      Kterou knihu? Babička
#      Už je vypůjčená.
#      Kterou knihu? konec
#      Saturnin (Zdeněk Jirotka)
#      Babička (Božena Němcová) – vypůjčená
#      Krakatit (Karel Čapek)


class Kniha:
    def __init__(self, nazev, autor):
        self.nazev = nazev
        self.autor = autor
        self.vypujcena = False

    def __str__(self):
        text = f"{self.nazev} ({self.autor})"
        if self.vypujcena:
            text += " – vypůjčená"
        return text

    def pujc(self):
        if self.vypujcena:
            return False
        self.vypujcena = True
        return True


def najdi(knihy, nazev):
    for kniha in knihy:
        if kniha.nazev == nazev:
            return kniha
    return None


knihy = [
    Kniha("Saturnin", "Zdeněk Jirotka"),
    Kniha("Babička", "Božena Němcová"),
    Kniha("Krakatit", "Karel Čapek"),
]

while True:
    nazev = input("Kterou knihu? ").strip()
    if nazev == "konec":
        break

    kniha = najdi(knihy, nazev)
    if kniha is None:
        print("Tuhle knihu tu nemáme.")
    elif kniha.pujc():
        print("Půjčeno.")
    else:
        print("Už je vypůjčená.")

for kniha in knihy:
    print(kniha)
