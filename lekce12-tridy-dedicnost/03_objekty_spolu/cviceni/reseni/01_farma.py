# Řešení cvičení 1 – Objekty spolu
# Tvoje řešení může vypadat jinak, a to je v pořádku.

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


class Zvire:
    def __init__(self, jmeno):
        self.jmeno = jmeno

    def zvuk(self):
        return "..."

    def ozvi_se(self):
        print(f"{self.jmeno}: {self.zvuk()}")


class Pes(Zvire):
    def zvuk(self):
        return "Haf!"


class Kocka(Zvire):
    def zvuk(self):
        return "Mňau!"


class Krava(Zvire):
    def zvuk(self):
        return "Bů!"


class Ryba(Zvire):
    pass


farma = [Pes("Rex"), Kocka("Micka"), Krava("Stračena"), Ryba("Nemo")]
for zvire in farma:
    zvire.ozvi_se()

# ozvi_se je napsaná jen ve Zvire a volá self.zvuk(). Python hledá
# zvuk od třídy zvířete, které se zrovna ozývá. Ryba vlastní zvuk
# nemá, a tak dojde až do Zvire.
