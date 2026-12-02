# Cvičení 1 – Objekty spolu
# Doplň kód pod zadání a soubor spusť (Run).

# Na farmě je spousta zvířat a každé se ozývá jinak.
#
#    Napiš třídu Zvire. __init__ dostane jméno, metoda zvuk vrátí "..."
#    (obecné zvíře nevíme, jak zní) a metoda ozvi_se vypíše jméno
#    a zvuk.
#
#    Pak napiš potomky Pes, Kocka a Krava. Každý přepíše jen metodu
#    zvuk. ozvi_se nepřepisuj, napíšeš ji jen jednou ve Zvire.
#
#    Nakonec napiš potomka Ryba, který nepřepíše nic. Třída ale musí mít
#    pod class aspoň jeden odsazený řádek. Když v ní nic není, napiš
#    tam pass. To je příkaz, který nedělá nic:
#
#        class Ryba(Zvire):
#            pass
#
#    Dej všechna zvířata do jednoho seznamu a v cyklu je nech ozvat:
#
#      Rex: Haf!
#      Micka: Mňau!
#      Stračena: Bů!
#      Nemo: ...
#
#    V cyklu nesmí být žádný if.
