# ---------------------------------------------
#  Typy, které znáš
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Za deset lekcí jsi poznala hodně druhů hodnot. Python jim říká typy.
# Funkce type() z lekce 7 ti řekne, jakého typu hodnota je:
print(type(42))                     # <class 'int'>
print(type(2.5))                    # <class 'float'>
print(type("Anna"))                 # <class 'str'>
print(type(True))                   # <class 'bool'>
print(type(["Anna", "Petra"]))      # <class 'list'>
print(type({"Anna": "dort"}))       # <class 'dict'>

# Slovo class zatím přeskoč. Vrátíš se k němu ve třetím souboru.


# Typ určuje, co s hodnotou jde dělat. Text umí upper, seznam append:
jmeno = "pyladies"
print(jmeno.upper())        # PYLADIES

hoste = ["Anna", "Petra"]
hoste.append("Jana")
print(hoste)                # ['Anna', 'Petra', 'Jana']

# upper a append jsou metody. Metoda je funkce, která patří k typu.
# Píše se za tečku a pracuje s hodnotou před tečkou.
#
# Seznam upper neumí, protože upper patří k textům:
#
#     hoste.upper()
#     AttributeError: 'list' object has no attribute 'upper'
#
# Tuhle hlášku v této lekci uvidíš ještě mnohokrát.


# Pro víc údajů o jedné věci máš dva typy. V lekci 8 to byla n-tice.
# Údaje v ní nemají popisky, musíš si pamatovat, co je na kterém místě:
anna = ("Anna", 34)
print(anna[1])              # 34

# V lekci 9 přišel slovník. Klíče jsou popisky, takže je hned vidět,
# co je co:
anna = {"jmeno": "Anna", "vek": 34}
print(anna["vek"])          # 34

# Na záznamy je slovník dobrý a často stačí. Má ale jedno omezení:
# drží jen data. Co se s nimi smí dělat, ve slovníku napsané není.
# Kdy to vadí, ukáže další soubor.
