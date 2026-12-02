# ---------------------------------------------
#  Třída a instance
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# V prvním souboru vypsalo type() slovo class. class znamená třída.
# Třída je popis jednoho typu: jaká data jeho hodnoty mají a co umí.
# str je třída všech textů, list třída všech seznamů.
#
# Jedna konkrétní hodnota podle třídy se jmenuje objekt nebo instance.
# Obě slova znamenají totéž. "ahoj" a "kino" jsou dvě instance třídy
# str:
pozdrav = "ahoj"
misto = "kino"

print(pozdrav.upper())      # AHOJ
print(misto.upper())        # KINO

# Metodu upper mají oba texty společnou. Je napsaná jednou, ve třídě
# str. Data má ale každý text svoje.


# Třída je jako formulář na založení účtu v bance. Říká, jaké kolonky
# účet má (majitel, zůstatek) a co s ním jde dělat (vložit, vybrat).
# Formulář je jen jeden. Vyplněných formulářů, tedy účtů, může být,
# kolik chceš, a v každém jsou jiné údaje:
#
#        třída Ucet             instance
#     ┌──────────────┐      ┌─────────────────┐
#     │ majitel      │ ───▶ │ majitel: Anna   │
#     │ zustatek     │      │ zustatek: 1000  │
#     │              │      └─────────────────┘
#     │ vloz()       │      ┌─────────────────┐
#     │ vyber()      │ ───▶ │ majitel: Petra  │
#     └──────────────┘      │ zustatek: 250   │
#                           └─────────────────┘
#
# (Ukazuje to obrázek trida_a_instance.png.)


# Instanci vytvoříš tak, že třídu zavoláš. Dělala jsi to od začátku
# kurzu, jen jsi tomu říkala funkce int a str:
cislo = int("42")
text = str(42)

print(type(cislo))          # <class 'int'>
print(type(text))           # <class 'str'>

# int("42") vytvoří nový objekt třídy int.


# V Pythonu je objektem každá hodnota: text, číslo, seznam, slovník,
# True i None. Třídy pro texty a čísla v Pythonu už jsou. Třída pro
# účet v bance, sál v kině nebo nákupní košík v něm není. Tu si napíšeš.
