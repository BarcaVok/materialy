# Řešení cvičení 3 – Výjimky
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Kalendář si ukládá schůzky na čas ve tvaru hodina:minuta.
#
#    Napiš třídu Termin. Konstruktor dostane hodinu a minutu jako čísla.
#    Hodina musí být 0 až 23 a minuta 0 až 59, jinak konstruktor
#    vyvolá ValueError s hláškou, co je špatně. __str__ vrátí čas
#    ve tvaru 9:30.
#
#    Pak napiš funkci z_textu(text), která z textu "9:30" udělá Termin.
#    Text rozděl metodou split(":"). Když nevyjdou přesně dvě části,
#    vyvolej ValueError. Obě části převeď na int. Když převod spadne,
#    chyť ho a vyvolej ValueError s vlastní, českou hláškou. raise jde
#    napsat i dovnitř except. Když takovou chybu nikdo nechytí, Python
#    vypíše obě hlášky, anglickou i tvou, a mezi ně napíše During
#    handling of the above exception, another exception occurred.
#    Platí ta poslední.
#
#    Nakonec projdi seznam časů níž. Platné vypiš, u neplatných vypiš
#    důvod. Program nesmí spadnout:
#
#      Schůzka v 9:30
#      Neplatný čas 25:00: Hodina musí být od 0 do 23.
#      Neplatný čas 8:75: Minuta musí být od 0 do 59.
#      Neplatný čas oběd: Čas musí mít tvar hodina:minuta.
#      Neplatný čas 12:pul: Hodina i minuta musí být čísla.
#      Schůzka v 14:05
#
#    Pozor na 14:05: minuta 5 se vypíše jako 05. f-string to umí:
#    f"{minuta:02}" doplní číslo nulou zleva na dvě číslice.

casy = ["9:30", "25:00", "8:75", "oběd", "12:pul", "14:05"]


class Termin:
    def __init__(self, hodina, minuta):
        if hodina < 0 or hodina > 23:
            raise ValueError("Hodina musí být od 0 do 23.")
        if minuta < 0 or minuta > 59:
            raise ValueError("Minuta musí být od 0 do 59.")
        self.hodina = hodina
        self.minuta = minuta

    def __str__(self):
        return f"{self.hodina}:{self.minuta:02}"


def z_textu(text):
    casti = text.split(":")
    if len(casti) != 2:
        raise ValueError("Čas musí mít tvar hodina:minuta.")
    try:
        hodina = int(casti[0])
        minuta = int(casti[1])
    except ValueError:
        raise ValueError("Hodina i minuta musí být čísla.")
    return Termin(hodina, minuta)


# raise jde použít i uvnitř except: chytíš anglickou hlášku od int
# a místo ní vyvoláš svou. Všechny čtyři hlášky jsou ValueError, a tak
# je dole chytí jeden except.
for text in casy:
    try:
        termin = z_textu(text)
        print(f"Schůzka v {termin}")
    except ValueError as chyba:
        print(f"Neplatný čas {text}: {chyba}")
