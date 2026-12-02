# ---------------------------------------------
#  Kde slovník nestačí
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Celou lekci budeš pracovat s účtem v bance. Účet má majitele
# a zůstatek a platí pro něj dvě pravidla:
#
# - vložit nebo vybrat jde jen kladnou částku,
# - vybrat jde jen tolik, kolik na účtu je.
#
# Se slovníkem z lekce 9 a funkcemi z lekce 5 to napsat umíš. Funkce
# nic nevypisují, jen vrátí, jestli se to povedlo. Mluví až program,
# jako v kině v lekci 10:
def vloz(ucet, castka):
    if castka <= 0:
        return False
    ucet["zustatek"] += castka
    return True


def vyber(ucet, castka):
    if castka <= 0 or castka > ucet["zustatek"]:
        return False
    ucet["zustatek"] -= castka
    return True


anna = {"majitel": "Anna", "zustatek": 1000}

vloz(anna, 500)
if not vyber(anna, 5000):
    print("Výběr se nepovedl.")         # Výběr se nepovedl.
print(anna["zustatek"])                 # 1500


# Zatím je všechno v pořádku. Program ale roste. Za měsíc dopíšeš úplně
# jinam do programu placení kartou:
def zaplat_kartou(ucet, castka):
    ucet["zustatek"] -= castka
    print(f"Zaplaceno {castka} Kč.")


zaplat_kartou(anna, 3000)               # Zaplaceno 3000 Kč.
print(anna["zustatek"])                 # -1500

# Účet je v mínusu. Pravidlo bylo napsané ve funkci vyber, jenže nová
# funkce o ní nevěděla. Ve slovníku nic neříká, že k účtu nějaké
# funkce patří a že se mají použít.


# Druhá potíž: slovník skládáš ručně, takže na údaj můžeš zapomenout:
eva = {"majitel": "Eva"}

# Python nic nenamítne. Spadne to až mnohem později, v úplně jiné části
# programu:
#
#     vloz(eva, 100)
#     KeyError: 'zustatek'


# Co bys potřebovala:
#
# - aby každý účet měl všechny údaje hned od začátku,
# - aby operace patřily přímo k účtu, jako upper patří k textu.
#   Psala bys anna.vyber(300) a hned by bylo vidět, co s účtem jde
#   dělat. Pravidlo by bylo napsané na jednom místě.
#
# Přesně to umí třída. Je to vlastní typ, který si napíšeš sama: data
# i funkce, které s nimi pracují, na jednom místě.
