# ---------------------------------------------
#  Kterou chybu chytat
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Za except patří jméno chyby. Najdeš ho na posledním řádku hlášky,
# před dvojtečkou, tak jak ses to učila v lekci 7.
#
# except chytí jen chybu, kterou jmenuje. Ceník je slovník z lekce 9
# a zboží, které v něm není, skončí hláškou KeyError:
cenik = {"rohlík": 3, "mléko": 25}

zbozi = "chleba"
try:
    print(cenik[zbozi])
except KeyError:
    print(f"{zbozi} v ceníku není.")        # chleba v ceníku není.

# Kdyby tam bylo except ValueError, KeyError by prošel a program by
# spadl. Proto jméno chyby vždycky opiš z hlášky.


# Chyby jsou třídy a tvoří strom, to víš z konce lekce 12. except
# chytí jmenovanou chybu i všechny její potomky. Dělení nulou je druh
# aritmetické chyby:
pocet_lidi = 0
try:
    print(1000 / pocet_lidi)
except ArithmeticError:
    print("Nulou dělit nejde.")             # Nulou dělit nejde.

# ZeroDivisionError dědí od ArithmeticError, a tak ho except
# ArithmeticError chytí. Platí test „je“ z lekce 12: dělení nulou JE
# aritmetická chyba.
#
# Většinou ale chceš chytat tu nejpřesnější chybu, ZeroDivisionError.
# Proč nechytat moc široce, ukáže další soubor.


# Chybu jde chytit i v jiné funkci. Hláška se šíří od místa, kde
# vznikla, ven přes všechna volání, dokud ji někdo nechytí:
def cena(zbozi):
    return cenik[zbozi]


try:
    print(cena("máslo"))
except KeyError:
    print("Máslo v ceníku není.")           # Máslo v ceníku není.

# Funkce cena o try nic neví. KeyError vznikl v ní, vyletěl ven
# a chytil ho až try kolem volání. Je to stejná cesta, kterou jsi
# v lekci 7 četla v hlášce odspodu nahoru.
