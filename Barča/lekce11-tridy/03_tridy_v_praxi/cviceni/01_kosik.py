# Cvičení 1 – Třídy v praxi
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Kosik pro nákupní košík v e-shopu:
#    - nový košík je prázdný: __init__ nastaví atribut polozky na
#      prázdný seznam,
#    - metoda pridej dostane název a cenu a přidá do seznamu n-tici
#      (nazev, cena),
#    - metoda celkem vrátí součet cen,
#    - __str__ vrátí každou položku na vlastním řádku a pod nimi součet.
#      U prázdného košíku vrátí "Košík je prázdný."
#
#    Řádky si skládej do seznamu a nakonec je spoj metodou join z lekce 8
#    se znakem nového řádku: "\n".join(radky).
#
#    Vypiš prázdný košík, pak do něj přidej tři věci a vypiš ho znovu:
#
#      Košík je prázdný.
#      rohlík: 3 Kč
#      mléko: 25 Kč
#      máslo: 60 Kč
#      Celkem: 88 Kč
