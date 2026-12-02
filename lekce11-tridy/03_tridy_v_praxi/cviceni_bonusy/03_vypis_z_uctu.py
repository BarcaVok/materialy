# Bonus 3 – Třídy v praxi
# Doplň kód pod zadání a soubor spusť (Run).

# Banka posílá výpis z účtu. Napiš třídu Ucet, která si pamatuje
#    každý pohyb:
#    - __init__ dostane majitele, zůstatek je 0 a pohyby prázdný seznam,
#    - vloz a vyber hlídají pravidla jako v souboru
#      02_pravidla_v_metodach.py a vrací True nebo False. Každý povedený
#      pohyb přidají do seznamu: vklad jako kladné číslo, výběr jako
#      záporné. Nepovedený pohyb se do výpisu nezapíše,
#    - __str__ vrátí celý výpis: nadpis, pohyby a zůstatek.
#
#      Výběr se nepovedl.
#      Výpis účtu Anna
#        +1000 Kč
#        -300 Kč
#        +50 Kč
#      Zůstatek: 750 Kč
#
#    Anna vloží 1000, vybere 300, zkusí vybrat 5000 a vloží 50.
#
#    Znaménko + před kladným číslem vypíše f-string, když za číslo
#    napíšeš :+. Třeba f"{castka:+}" vypíše +1000 i -300.
