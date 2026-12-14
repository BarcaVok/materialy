# Cvičení 2 – Výjimky
# Nejdřív odhadni, potom soubor spusť (Run).

# Ke každému bloku dopiš do komentáře, co vypíše. Když podle tebe
#    program spadne, napiš, jakou chybou. Pak soubor spusť a porovnej.
#    Blok, kvůli kterému program spadne, zakomentuj a spusť znovu, ať
#    vidíš i ty další.

ceny = {"káva": 55, "čaj": 40}

# 1 ?
try:
    print(ceny["káva"])
except KeyError:
    print("Tohle nevedeme.")

# 2 ?
try:
    print(ceny["kakao"])
except KeyError:
    print("Tohle nevedeme.")

# 3 ?
try:
    print(int("12 Kč"))
except ValueError:
    print("Cena není číslo.")

# 4 ?
try:
    print(ceny["kakao"])
except ValueError:
    print("Tohle nevedeme.")

# 5 ?
try:
    print(ceny["čaj"] / 0)
except ArithmeticError:
    print("Nulou dělit nejde.")
