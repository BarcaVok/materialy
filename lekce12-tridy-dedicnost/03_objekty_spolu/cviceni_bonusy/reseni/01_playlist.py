# Řešení bonusu 1 – Objekty spolu
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Playlist obsahuje skladby i díly podcastů.
#
#    Napiš třídu Skladba: __init__ dostane název a délku v sekundách,
#    metoda delka vrátí délku a __str__ vrátí název a délku ve tvaru
#    minuty:sekundy, třeba "Holky z naší školky (2:45)".
#
#    Napiš potomka Podcast. Má navíc číslo dílu a __str__ přepíše tak,
#    aby začínal "Díl 12: ".
#
#    Napiš třídu Playlist, která MÁ seznam skladeb a podcastů. Metoda
#    pridej přidá položku, metoda celkem vrátí součet délek v sekundách
#    a __str__ vrátí název playlistu, položky očíslované od 1 a celkovou
#    délku:
#
#      Na cestu
#      1. Holky z naší školky (2:45)
#      2. Díl 12: Jak na Python (41:07)
#      3. Jožin z bažin (3:58)
#      Celkem: 47:50
#
#    Minuty jsou sekundy // 60, zbylé sekundy sekundy % 60. Aby se
#    sekundy vypsaly vždycky dvěma číslicemi (2:05, ne 2:5), použij
#    ve f-stringu {sekundy:02}.
#
#    Převod na minuty:sekundy budeš potřebovat dvakrát. Napiš si na něj
#    obyčejnou funkci mimo třídy.


def minuty(sekundy):
    return f"{sekundy // 60}:{sekundy % 60:02}"


class Skladba:
    def __init__(self, nazev, sekundy):
        self.nazev = nazev
        self.sekundy = sekundy

    def __str__(self):
        return f"{self.nazev} ({minuty(self.delka())})"

    def delka(self):
        return self.sekundy


class Podcast(Skladba):
    def __init__(self, nazev, sekundy, dil):
        super().__init__(nazev, sekundy)
        self.dil = dil

    def __str__(self):
        return f"Díl {self.dil}: {super().__str__()}"


class Playlist:
    def __init__(self, nazev):
        self.nazev = nazev
        self.polozky = []

    def __str__(self):
        radky = [self.nazev]
        for cislo, polozka in enumerate(self.polozky, start=1):
            radky.append(f"{cislo}. {polozka}")
        radky.append(f"Celkem: {minuty(self.celkem())}")
        return "\n".join(radky)

    def pridej(self, polozka):
        self.polozky.append(polozka)

    def celkem(self):
        soucet = 0
        for polozka in self.polozky:
            soucet += polozka.delka()
        return soucet


playlist = Playlist("Na cestu")
playlist.pridej(Skladba("Holky z naší školky", 165))
playlist.pridej(Podcast("Jak na Python", 2467, 12))
playlist.pridej(Skladba("Jožin z bažin", 238))
print(playlist)

# Playlist je objekt, který má jiné objekty. Podcast je druh skladby,
# a tak ho playlist bere stejně jako skladbu. Ptá se jen na delka()
# a na text a každá položka odpoví po svém.
