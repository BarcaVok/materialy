# Řešení cvičení 2 – Výjimky
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Ke každému bloku dopiš do komentáře, co vypíše. Když podle tebe
#    program spadne, napiš, jakou chybou. Pak soubor spusť a porovnej.
#    Blok, kvůli kterému program spadne, zakomentuj a spusť znovu, ať
#    vidíš i ty další.

ceny = {"káva": 55, "čaj": 40}

# 1  55. Klíč existuje, chyba nenastane a except se přeskočí.
try:
    print(ceny["káva"])
except KeyError:
    print("Tohle nevedeme.")

# 2  Tohle nevedeme. KeyError a except KeyError k sobě sedí.
try:
    print(ceny["kakao"])
except KeyError:
    print("Tohle nevedeme.")

# 3  Cena není číslo. int neumí převést text s mezerou a Kč.
try:
    print(int("12 Kč"))
except ValueError:
    print("Cena není číslo.")

# 4  Spadne: KeyError: 'kakao'. except chytá jen ValueError, a tak
#    KeyError projde. Proto je tady blok zakomentovaný.
# try:
#     print(ceny["kakao"])
# except ValueError:
#     print("Tohle nevedeme.")

# 5  Nulou dělit nejde. ZeroDivisionError je druh ArithmeticError.
try:
    print(ceny["čaj"] / 0)
except ArithmeticError:
    print("Nulou dělit nejde.")
