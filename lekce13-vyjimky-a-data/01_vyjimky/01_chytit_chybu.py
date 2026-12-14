# ---------------------------------------------
#  Chybu jde chytit
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Od lekce 7 umíš chybovou hlášku přečíst. Program, který dostane od
# uživatelky nesmysl, ale pořád spadne:
#
#     cislo = int("ahoj")
#     ValueError: invalid literal for int() with base 10: 'ahoj'
#
# Odborně se takové chybě říká výjimka. Python ji vyvolá, a když se
# o ni nikdo nepostará, program skončí.


# Postarat se o ni můžeš sama. Kód, který může spadnout, dáš pod try.
# Co se má stát, když spadne, napíšeš pod except a jméno chyby:
odpoved = "ahoj"
try:
    cislo = int(odpoved)
    print(f"Číslo je {cislo}.")
except ValueError:
    print(f"{odpoved} není číslo.")         # ahoj není číslo.

print("Program běží dál.")                  # Program běží dál.

# Python provádí řádky pod try. Když jeden z nich vyvolá ValueError,
# zbytek bloku try přeskočí a pokračuje blokem except. Program
# nespadne a jede dál za celým try/except.
#
# Když žádná chyba nenastane, blok except se přeskočí:
odpoved = "42"
try:
    cislo = int(odpoved)
    print(f"Číslo je {cislo}.")             # Číslo je 42.
except ValueError:
    print(f"{odpoved} není číslo.")

# (Ukazuje to obrázek try_except.png.)


# Doteď jsi vstup kontrolovala metodou isdigit z lekce 6. Ta ale
# odpoví jen na otázku „jsou tu samé číslice?“. Některá čísla číslicemi
# nejsou:
for odpoved in ["42", "-5", "ahoj"]:
    print(odpoved, odpoved.isdigit())
# 42 True
# -5 False
# ahoj False

# "-5" je pro int() v pořádku, isdigit ho ale odmítne. try se ptá
# přímo int(): zvládneš tohle převést? A ten to ví nejlíp.
for odpoved in ["42", "-5", "ahoj"]:
    try:
        print(f"{odpoved} → {int(odpoved)}")
    except ValueError:
        print(f"{odpoved} → není číslo")
# 42 → 42
# -5 → -5
# ahoj → není číslo
