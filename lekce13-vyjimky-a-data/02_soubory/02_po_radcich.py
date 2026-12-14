# ---------------------------------------------
#  Soubor po řádcích
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

from pathlib import Path

slozka = Path(__file__).parent

# Soubor jde procházet cyklem for, stejně jako text nebo seznam. Každé
# kolo dostaneš jeden řádek:
with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    for radek in soubor:
        print("- " + radek)
# - rohlíky
#
# - mléko
#
# - máslo
#
# - jablka
#

# Odkud ty prázdné řádky? Každý řádek souboru končí znakem nového
# řádku \n z lekce 6. Python ho z řádku neodstraní a print pak přidá
# další. Proto se po každé položce odřádkuje dvakrát.
#
# Konec řádku i mezery okolo odstraní strip, který už znáš:
polozky = []
with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    for radek in soubor:
        polozky.append(radek.strip())

print(polozky)              # ['rohlíky', 'mléko', 'máslo', 'jablka']

# Teď je nákup obyčejný seznam z lekce 8 a dál s ním pracuješ jako
# s každým jiným seznamem:
print(len(polozky))         # 4
print(polozky[0])           # rohlíky
