# ---------------------------------------------
#  Když soubor chybí
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

from pathlib import Path

slozka = Path(__file__).parent

# Otevřít soubor, který neexistuje, skončí chybou FileNotFoundError.
# Na rozdíl od překlepu v programu je to chyba, kterou můžeš čekat:
# soubor někdo smazal, přejmenoval nebo ho ještě nevytvořil. Tak ji
# chytíš, jako v první složce:
try:
    with open(slozka / "seznam_na_vanoce.txt", encoding="utf-8") as soubor:
        print(soubor.read())
except FileNotFoundError:
    print("Seznam na Vánoce ještě nemáš.")
# Seznam na Vánoce ještě nemáš.


# Často se to hodí pro soubor, který program sám vytváří, třeba
# poznámky. Napoprvé soubor není, a tak program začne s prázdným
# seznamem:
poznamky = []
try:
    with open(slozka / "poznamky.txt", encoding="utf-8") as soubor:
        for radek in soubor:
            poznamky.append(radek.strip())
except FileNotFoundError:
    print("Zatím žádné poznámky.")          # Zatím žádné poznámky.

print(len(poznamky))                        # 0

# Ostatní chyby nech spadnout. Když je soubor rozbitý nebo program
# nemá právo ho číst, je lepší se to dozvědět než pokračovat
# s prázdným seznamem.
