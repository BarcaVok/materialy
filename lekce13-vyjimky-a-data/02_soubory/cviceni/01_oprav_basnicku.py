# Cvičení 1 – Soubory
# Oprav kód a soubor spusť (Run).

# Program má vypsat básničku ze souboru basnicka.txt, který leží
#    vedle něj, odsazenou o dvě mezery:
#
#      Básnička o kódu:
#
#        Ráno káva, večer kód,
#        sem tam chyba, sem tam dvě.
#        Python ale ví, co chci,
#        když mu řeknu, kde co je.
#
#    Má ale dvě chyby. Spusť ho, oprav první a spusť znovu.

print("Básnička o kódu:")
print()

with open("basnicka.txt", encoding="utf-8") as soubor:
    for radek in soubor:
        print("  " + radek)
