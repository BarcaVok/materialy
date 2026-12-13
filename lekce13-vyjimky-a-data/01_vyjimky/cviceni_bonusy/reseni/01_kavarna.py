# Řešení bonusu 1 – Výjimky
# Tvoje řešení může vypadat jinak, a to je v pořádku.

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

celkem = 0
for napoj in objednavka:
    try:
        celkem += cenik[napoj]
    except KeyError:
        print(f"Nápoj {napoj} nevedeme.")

print(f"Celkem: {celkem} Kč")

# Obě verze fungují. U slovníku je běžnější if napoj in cenik, protože
# chybějící nápoj tu není chyba, ale obyčejná situace. try se vyplatí
# tam, kde se dopředu zeptat nejde, jako u int(input()).
