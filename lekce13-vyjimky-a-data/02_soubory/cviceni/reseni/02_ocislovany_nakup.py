# Řešení cvičení 2 – Soubory
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Vedle programu leží nakup.txt. Někdo do něj mezi položky nechal
#    prázdné řádky.
#
#    Přečti nákup, prázdné řádky přeskoč a zapiš položky očíslované do
#    nového souboru nakup_cisla.txt vedle programu. Nakonec vypiš, kolik
#    položek jsi zapsala:
#
#      Počet položek: 5
#
#    V souboru nakup_cisla.txt pak má být:
#
#      1. rohlíky
#      2. mléko
#      3. máslo
#      4. jablka
#      5. čaj

from pathlib import Path

slozka = Path(__file__).parent

polozky = []
with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    for radek in soubor:
        polozka = radek.strip()
        if polozka != "":
            polozky.append(polozka)

with open(slozka / "nakup_cisla.txt", mode="w", encoding="utf-8") as soubor:
    for cislo, polozka in enumerate(polozky, start=1):
        print(f"{cislo}. {polozka}", file=soubor)

print(f"Počet položek: {len(polozky)}")
