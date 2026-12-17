# Řešení cvičení 4 – Výjimky
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Na pozvánku na oslavu odpovídají rodiny, kolik jich přijde. Pár
#    odpovědí je nesmysl a ty program přeskočí. Má vypsat:
#
#      Odpověď 'nevím' přeskakuji.
#      Odpověď '' přeskakuji.
#      Přijde 8 lidí.
#
#    Nic nespadne a hlášky o přeskočení sedí, jen lidí vyjde víc. Dej
#    breakpoint na řádek celkem += pocet a spusť debugger. Mačkej
#    Continue a v panelu Variables sleduj odpoved, pocet a celkem.
#    Co je v pocet v kole, kdy je odpověď 'nevím'? Odkud se tam vzalo?

odpovedi = ["2", "1", "nevím", "3", "", "2"]

celkem = 0
for odpoved in odpovedi:
    try:
        pocet = int(odpoved)
    except ValueError:
        print(f"Odpověď '{odpoved}' přeskakuji.")
        continue
    celkem += pocet

print(f"Přijde {celkem} lidí.")


# V kole s odpovědí 'nevím' int spadl a do pocet se nic nového
# neuložilo. Zůstala v ní jednička z minulého kola a řádek
# celkem += pocet ji přičetl podruhé. U prázdné odpovědi se stejně
# přičetla trojka.
#
# Hláška o přeskočení se vypsala, ale přeskočení ne: program po except
# pokračoval dál pod try/except. continue z lekce 4 skočí rovnou na
# další kolo, a tak se špatná odpověď opravdu přeskočí.
#
# Šlo by taky dát celkem += pocet do try hned pod int. Pak by se ale
# do try dostal řádek, který spadnout nemůže, a to jsme si řekli, že
# nechceme.
#
# Bez opravy program vypsal Přijde 12 lidí.
