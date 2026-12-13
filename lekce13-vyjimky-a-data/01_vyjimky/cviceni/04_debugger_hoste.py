# Cvičení 4 – Výjimky
# Spusť soubor (Run). Výsledek je špatný. Najdi chybu debuggerem.

# Na pozvánku na oslavu odpovídají rodiny, kolik jich přijde. Pár
#    odpovědí je nesmysl a ty program přeskočí. Má vypsat:
#
#      Odpověď 'nevím' přeskakuji.
#      Odpověď '' přeskakuji.
#      Přijde 8 lidí.
#
#    Nic nespadne a hlášky o přeskočení sedí, jen lidí vyjde víc. Dej
#    breakpoint na řádek celkem += pocet a spusť debugger. Mačkej
#    Continue a v panelu Variables sleduj odpoved, pocet a celkem.
#    Co je v pocet v kole, kdy je odpověď 'nevím'? Odkud se tam vzalo?

odpovedi = ["2", "1", "nevím", "3", "", "2"]

celkem = 0
for odpoved in odpovedi:
    try:
        pocet = int(odpoved)
    except ValueError:
        print(f"Odpověď '{odpoved}' přeskakuji.")
    celkem += pocet

print(f"Přijde {celkem} lidí.")
