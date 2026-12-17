# ---------------------------------------------
#  Nechytej všechno
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Za except jméno chyby psát nemusíš. Pak chytí úplně každou. Zní to
# pohodlně, ale je to past. Program má spočítat průměr a u prázdného
# seznamu to ohlásit:
def prumer(cisla):
    return sum(cisla) / len(cilsa)


try:
    print(prumer([2, 4, 6]))
except:
    print("Seznam je prázdný.")             # Seznam je prázdný.

# Seznam prázdný není. Ve funkci je překlep, cilsa místo cisla, a Python
# vyvolal NameError. VS Code ho dokonce podtrhne. except bez jména ho
# ale chytil a vypsal nesmysl. Program se tváří, že funguje, a chybu
# bys hledala dlouho.
#
# Stejná past je except Exception. Uvidíš ho v cizím kódu často.
# Exception je předek skoro všech chyb, takže chytí i NameError.


# Se jménem chyby to dopadne jinak:
#
#     try:
#         print(prumer([2, 4, 6]))
#     except ZeroDivisionError:
#         print("Seznam je prázdný.")
#
#     NameError: name 'cilsa' is not defined. Did you mean: 'cisla'?
#
# ZeroDivisionError se nestal, NameError except nechytí a program spadne
# s hláškou, která přesně ukazuje překlep. To je to, co chceš.


# Pravidla:
#
# - Chytej jen chybu, kterou čekáš a víš, co s ní udělat. Typicky
#   vstup od uživatelky nebo data ze souboru.
# - Vždycky napiš jméno chyby, a co nejpřesnější.
# - Do try dej jen řádky, které tu chybu můžou vyvolat. Čím víc kódu
#   je pod try, tím víc chyb se schová.
# - Chybu v programu (překlep, špatnou proměnnou) nechytej. Má spadnout,
#   abys ji našla a opravila.
#
# V prvních ukázkách byl pod try i print. Tam byl schválně, aby bylo
# vidět, že se zbytek bloku try po chybě přeskočí. Ve vlastních
# programech ho dej za try/except.
