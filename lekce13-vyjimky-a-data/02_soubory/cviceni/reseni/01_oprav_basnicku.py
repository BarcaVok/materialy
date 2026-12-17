# Řešení cvičení 1 – Soubory
# Tvoje řešení může vypadat jinak, a to je v pořádku.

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

from pathlib import Path

# Chyba 1: open("basnicka.txt") hledá soubor ve složce, ze které se
# program spouští, a to je celá složka s materiály, ne složka lekce.
# FileNotFoundError: [Errno 2] No such file or directory: 'basnicka.txt'
slozka = Path(__file__).parent

print("Básnička o kódu:")
print()

with open(slozka / "basnicka.txt", encoding="utf-8") as soubor:
    for radek in soubor:
        # Chyba 2: každý řádek končí \n a print přidá další, takže mezi
        # verši byly prázdné řádky. strip konec řádku odstraní.
        print("  " + radek.strip())
