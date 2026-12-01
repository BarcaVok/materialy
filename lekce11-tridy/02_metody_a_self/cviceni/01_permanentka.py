# Cvičení 1 – Metody a self
# Doplň kód pod zadání a soubor spusť (Run).

# Tenhle program drží permanentku do bazénu ve slovníku a vedle má
#    funkce, které s ní pracují. Přepiš ho na třídu Permanentka:
#    - údaje majitel a vstupy nastaví __init__, vstupy mají výchozí
#      hodnotu 10,
#    - z funkcí udělej metody vypis, pouzij a dobij.
#    Program pod funkcemi přepiš tak, aby používal objekty. Vypsat má
#    totéž co teď:
#
#      Anna: zbývá 10 vstupů
#      Anna: zbývá 9 vstupů
#      Petra: zbývá 0 vstupů
#      Permanentka je vyčerpaná.
#      Petra: zbývá 5 vstupů


def vypis(permanentka):
    print(f"{permanentka['majitel']}: zbývá {permanentka['vstupy']} vstupů")


def pouzij(permanentka):
    if permanentka["vstupy"] == 0:
        return False
    permanentka["vstupy"] -= 1
    return True


def dobij(permanentka, pocet):
    permanentka["vstupy"] += pocet


anna = {"majitel": "Anna", "vstupy": 10}
petra = {"majitel": "Petra", "vstupy": 0}

vypis(anna)
pouzij(anna)
vypis(anna)

vypis(petra)
if not pouzij(petra):
    print("Permanentka je vyčerpaná.")
dobij(petra, 5)
vypis(petra)
