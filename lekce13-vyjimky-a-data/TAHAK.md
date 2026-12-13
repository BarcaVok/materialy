# Tahák – Lekce 13: Výjimky, soubory a data

Rychlý přehled toho, co jsme se naučili. Klidně si ho vytiskni na A4.

## Výjimky

```python
try:
    cislo = int(odpoved)            # řádek, který může spadnout
except ValueError:                  # jméno chyby z posledního řádku hlášky
    print("To není číslo.")
```

- Když řádek pod `try` spadne, zbytek `try` se přeskočí a provede se
  `except`. Program pak jede dál.
- `except` chytí jmenovanou chybu i její potomky:
  `except ArithmeticError` chytí i `ZeroDivisionError`.
- Chyba ze funkce vyletí ven přes všechna volání, dokud ji někdo nechytí.
- **Vždycky napiš jméno chyby.** Samotné `except:` schová i překlep
  v programu.
- Chytej jen chybu, kterou čekáš a víš, co s ní: vstup, soubor, data.
  Do `try` dávej jen řádky, které ji můžou vyvolat.

### Vyvolat chybu sama

```python
class Ucet:
    def __init__(self, majitel, zustatek=0):
        if zustatek < 0:
            raise ValueError("Zůstatek nesmí být záporný.")
        ...

try:
    eva = Ucet("Eva", -5000)
except ValueError as chyba:
    print(f"Účet nevznikl: {chyba}")    # chyba se vypíše jako tvoje hláška
```

- `False` je běžné „teď to nejde“ (málo peněz, obsazené místo).
- `raise` je pro hodnotu, se kterou se nedá pokračovat.

## Soubory

```python
from pathlib import Path

slozka = Path(__file__).parent                  # složka, kde leží program

with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    obsah = soubor.read()                       # celý soubor jako text

with open(slozka / "nakup.txt", encoding="utf-8") as soubor:
    for radek in soubor:                        # po řádcích
        print(radek.strip())                    # strip smaže \n na konci

with open(slozka / "vystup.txt", mode="w", encoding="utf-8") as soubor:
    print("Ahoj", file=soubor)                  # zápis
```

- `Path(__file__).parent` vždycky. Samotné `open("nakup.txt")` hledá
  soubor ve složce, ze které se program spouští (kořen repozitáře).
- `with` soubor na konci bloku zavře sám.
- `mode="w"` soubor **nejdřív vymaže**. `mode="a"` přidává na konec.
- `encoding="utf-8"` vždycky, jinak se na Windows rozbijí háčky.
- Chybějící soubor: `except FileNotFoundError`.

## CSV

```python
import csv

with open(slozka / "vypis.csv", encoding="utf-8", newline="") as soubor:
    radky = list(csv.DictReader(soubor))    # seznam slovníků

radky[0]["castka"]                          # '-412'   pozor, text!
```

- Klíče jsou názvy sloupců z prvního řádku.
- **Všechno je text.** Čísla převeď (`int`, `float`) pod `try`
  a špatné řádky ohlas a přeskoč. Uklid udělej jednou, na začátku.
- Středníky místo čárek: `csv.DictReader(soubor, delimiter=";")`.
- Zápis: `csv.DictWriter(soubor, fieldnames=[...])`, `writeheader()`,
  `writerow(slovnik)`, soubor otevřený s `mode="w"` a `newline=""`.

### Vlastní čtečka: obecné v rodiči, rozdílné v potomkovi

```python
class CteckaCSV:
    def nacti(self, cesta):
        ...                                 # otevře soubor, projde řádky
        uklizeny = self.uklid(radek)        # Python hledá uklid od třídy objektu
        ...                                 # None = vynech, ValueError = ohlas a přeskoč

    def uklid(self, radek):
        return radek


class CteckaVypisu(CteckaCSV):
    def uklid(self, radek):                 # přepíše jen úklid
        radek["castka"] = int(radek["castka"])
        return radek


vypis = CteckaVypisu().nacti(slozka / "vypis.csv")
```

## Co se s daty dělá pořád dokola

```python
castky = []                             # sloupec
for radek in vypis:
    castky.append(radek["castka"])

vydaje = []                             # filtr
for radek in vypis:
    if radek["castka"] < 0:
        vydaje.append(radek)

skupiny = {}                            # skupiny: klíč → součet
for radek in vydaje:
    k = radek["kategorie"]
    vydaj = -radek["castka"]            # výdaj jako kladné číslo
    skupiny[k] = skupiny.get(k, 0) + vydaj

tabulka = {}                            # dva rozměry: měsíc → kategorie → součet
for radek in vydaje:
    mesic = radek["datum"][:7]
    if mesic not in tabulka:
        tabulka[mesic] = {}
    k = radek["kategorie"]
    vydaj = -radek["castka"]
    tabulka[mesic][k] = tabulka[mesic].get(k, 0) + vydaj
```

## Časté chyby

| Hláška | Co se většinou stalo |
|---|---|
| `FileNotFoundError: ... 'nakup.txt'` | chybí `Path(__file__).parent`, nebo překlep v názvu souboru |
| `UnicodeDecodeError` | chybí `encoding="utf-8"` |
| `TypeError: can only concatenate str (not "int") to str` | hodnota z CSV je text, nepřevedla jsi ji na číslo |
| `ValueError: invalid literal for int() with base 10: ''` | prázdná hodnota v datech, převod patří pod `try` |
| `KeyError: 'castka'` | překlep v názvu sloupce, nebo soubor má jiný oddělovač (`;`) |
| prázdné řádky mezi řádky výpisu | chybí `strip()` u řádků ze souboru |
| program „funguje“, ale vypisuje nesmysl | `except` bez jména chyby schoval chybu v programu |
| soubor je po spuštění prázdný nebo kratší | `mode="w"` ho vymazal, chtěla jsi `mode="a"` |
