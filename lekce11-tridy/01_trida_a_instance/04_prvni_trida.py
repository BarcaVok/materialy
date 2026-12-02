# ---------------------------------------------
#  První třída
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Třída začíná slovem class, za ním je název a dvojtečka. Uvnitř,
# odsazeně, je popsané, co třída obsahuje:
class Ucet:
    def __init__(self, majitel, zustatek):
        print(f"Zakládám účet, majitel: {majitel}")
        self.majitel = majitel
        self.zustatek = zustatek


# Instanci vytvoříš tak, že třídu zavoláš. Do závorek dáš údaje nového
# účtu:
anna = Ucet("Anna", 1000)       # Zakládám účet, majitel: Anna

# Výpis ukazuje, že se při vytvoření účtu spustila funkce __init__ ze
# třídy. Python ji zavolá sám pokaždé, když vzniká nový objekt. Říká se
# jí konstruktor: připraví nový objekt, aby měl všechna data, která
# potřebuje. init je zkratka anglického initialize, připravit.


# Údaje ze závorek dostane __init__ do parametrů majitel a zustatek.
# Navíc má jako první parametr self. Za self dosadí Python sám nový
# objekt, který se právě vytváří. Do závorek ho proto nepíšeš. Víc
# o self přijde v další složce.
#
# Řádek self.majitel = majitel uloží majitele do objektu. Vlevo je údaj
# objektu, vpravo parametr. Jmenují se stejně, protože obsahují totéž.
# Parametr po skončení __init__ zmizí, údaj v objektu zůstane.


# Údajům uloženým v objektu se říká atributy. Čteš je přes tečku:
print(anna.majitel)             # Anna
print(anna.zustatek)            # 1000

# Atribut je trochu jako klíč ve slovníku: anna.zustatek místo
# anna["zustatek"].


# Podle jedné třídy vytvoříš objektů, kolik chceš. Každý má svoje data:
petra = Ucet("Petra", 250)      # Zakládám účet, majitel: Petra

print(petra.zustatek)           # 250
print(anna.zustatek)            # 1000

print(type(petra))              # <class '__main__.Ucet'>

# Ucet je teď typ jako str nebo list. __main__ znamená, že třída
# vznikla v tvém programu, ne v Pythonu.


# Výpis v konstruktoru tu byl jen proto, abys viděla, kdy se volá.
# Normálně tam nebývá. Druhá verze třídy ho nemá a zůstatek má
# výchozí hodnotu, jako parametry funkcí v lekci 5. Nový účet bývá
# prázdný. Třída napsaná znovu nahradí tu předchozí, jako když do
# proměnné přiřadíš novou hodnotu:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek


jana = Ucet("Jana")
print(jana.zustatek)            # 0


# A teď druhá potíž z minulého souboru. Účet bez majitele nevytvoříš.
# Python to nedovolí hned na řádku, kde účet vzniká, ne až o sto řádků
# dál:
#
#     eva = Ucet()
#     TypeError: Ucet.__init__() missing 1 required positional
#     argument: 'majitel'
#
# Každý účet má všechny údaje od začátku.


# Pár zvyklostí:
#
# - Název třídy začíná velkým písmenem. Má-li víc slov, začíná velkým
#   písmenem každé: SporiciUcet. str, int a list jsou malými písmeny
#   jen z historických důvodů.
# - Názvy objektů a atributů se píšou jako proměnné, malými písmeny
#   s podtržítkem.
# - Dvě podtržítka na začátku a na konci jména znamenají, že funkci volá
#   Python sám, když ji potřebuje. Jednu další takovou poznáš ve třetí
#   složce.
#
# Účet zatím jen drží data. Vložit nebo vybrat peníze ještě neumí. To ho
# naučíš v další složce.
