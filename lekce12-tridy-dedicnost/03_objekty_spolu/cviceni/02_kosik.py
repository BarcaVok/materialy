# Cvičení 2 – Objekty spolu
# Doplň kód pod zadání a soubor spusť (Run).

# V minulé lekci držel košík položky jako n-tice (nazev, cena). Teď
# bude každá položka objekt.
#
#    Napiš třídu Polozka:
#    - __init__ dostane název, cenu za kus a počet kusů (výchozí 1),
#    - metoda cena_celkem vrátí cenu krát počet kusů,
#    - __str__ vrátí třeba "mléko: 2 ks po 25 Kč = 50 Kč".
#
#    A třídu Kosik:
#    - košík MÁ položky: __init__ nastaví prázdný seznam,
#    - metoda pridej dostane objekt Polozka a přidá ho do seznamu,
#    - metoda celkem sečte cena_celkem všech položek,
#    - __str__ vrátí každou položku na vlastním řádku a pod nimi součet.
#
#      rohlík: 4 ks po 3 Kč = 12 Kč
#      mléko: 2 ks po 25 Kč = 50 Kč
#      máslo: 1 ks po 60 Kč = 60 Kč
#      Celkem: 122 Kč
