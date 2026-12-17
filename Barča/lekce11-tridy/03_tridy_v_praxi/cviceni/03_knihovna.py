# Cvičení 3 – Třídy v praxi
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Kniha pro malou knihovnu:
#    - __init__ dostane název a autora. Nová kniha není vypůjčená,
#    - metoda pujc knihu vypůjčí a vrátí True. Když už vypůjčená je,
#      nezmění nic a vrátí False,
#    - __str__ vrátí název a autora. U vypůjčené knihy přidá
#      " – vypůjčená".
#
#    Pak napiš funkci najdi, která dostane seznam knih a název a vrátí
#    knihu s tím názvem, nebo None.
#
#    V knihovně jsou Saturnin (Zdeněk Jirotka), Babička (Božena
#    Němcová) a Krakatit (Karel Čapek). Ptej se na název knihy, dokud
#    někdo nenapíše "konec". Najdi ji a zkus ji půjčit. Nakonec vypiš
#    všechny knihy:
#
#      Kterou knihu? Babička
#      Půjčeno.
#      Kterou knihu? babička
#      Tuhle knihu tu nemáme.
#      Kterou knihu? Babička
#      Už je vypůjčená.
#      Kterou knihu? konec
#      Saturnin (Zdeněk Jirotka)
#      Babička (Božena Němcová) – vypůjčená
#      Krakatit (Karel Čapek)
