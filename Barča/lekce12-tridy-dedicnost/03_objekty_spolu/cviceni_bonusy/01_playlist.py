# Bonus 1 – Objekty spolu
# Doplň kód pod zadání a soubor spusť (Run).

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
