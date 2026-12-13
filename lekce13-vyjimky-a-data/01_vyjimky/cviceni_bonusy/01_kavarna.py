# Bonus 1 – Výjimky
# Doplň kód pod zadání a soubor spusť (Run).

# Kavárna má ceník ve slovníku. Objednávka je seznam nápojů.
#
#    Spočítej cenu objednávky. Nápoj, který v ceníku není, přeskoč
#    a vypiš, že ho nevedete. Hledání v ceníku napiš s try a except
#    KeyError, ne s in.
#
#      Nápoj kakao nevedeme.
#      Nápoj matcha nevedeme.
#      Celkem: 150 Kč
#
#    Pak se zamysli: která verze je přehlednější, s in, nebo s try?
#    Odpověz komentářem.

cenik = {"espresso": 45, "cappuccino": 65, "čaj": 40}
objednavka = ["espresso", "kakao", "cappuccino", "matcha", "čaj"]
