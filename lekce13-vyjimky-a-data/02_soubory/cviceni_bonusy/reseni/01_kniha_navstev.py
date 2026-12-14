# Řešení bonusu 1 – Soubory
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš knihu návštěv. Program se zeptá na jméno a přidá ho na konec
#    souboru kniha_navstev.txt vedle programu. Pak vypíše všechny, kdo
#    se zatím zapsali.
#
#    mode="w" by soubor pokaždé vymazal. Na přidávání na konec je
#    mode="a" (append, připojit). Když soubor ještě neexistuje, vytvoří
#    ho, stejně jako "w".
#
#    Spusť program několikrát za sebou:
#
#      Jak se jmenuješ? Anna
#      V knize návštěv jsou:
#      - Petra
#      - Anna

from pathlib import Path

slozka = Path(__file__).parent
kniha = slozka / "kniha_navstev.txt"

jmeno = input("Jak se jmenuješ? ").strip()

with open(kniha, mode="a", encoding="utf-8") as soubor:
    print(jmeno, file=soubor)

print("V knize návštěv jsou:")
with open(kniha, encoding="utf-8") as soubor:
    for radek in soubor:
        print("- " + radek.strip())
