# Cvičení 3 – Výjimky
# Doplň kód pod zadání a soubor spusť (Run).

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
