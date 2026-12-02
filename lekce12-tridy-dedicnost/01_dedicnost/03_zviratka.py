# ---------------------------------------------
#  Víc potomků jednoho rodiče
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Dědičnost není jen pro účty. Kotě a štěně mají hodně společného:
# obě mají jméno a obě jí. Každé ale dělá jiný zvuk. Společné věci
# patří do rodiče, rozdílné do potomků:
class Zviratko:
    def __init__(self, jmeno):
        self.jmeno = jmeno

    def snez(self, jidlo):
        print(f"{self.jmeno}: Mňam, {jidlo} mi chutná.")


class Kotatko(Zviratko):
    def zamnoukej(self):
        print(f"{self.jmeno}: Mňau!")


class Stenatko(Zviratko):
    def zastekej(self):
        print(f"{self.jmeno}: Haf!")


micka = Kotatko("Micka")
rex = Stenatko("Rex")

micka.snez("myš")           # Micka: Mňam, myš mi chutná.
rex.snez("kost")            # Rex: Mňam, kost mi chutná.
micka.zamnoukej()           # Micka: Mňau!
rex.zastekej()              # Rex: Haf!

#      ──────────────────────────────────────
#           Zviratko           __init__, snez
#            ↑      ↑
#      Kotatko      Stenatko
#      zamnoukej    zastekej
#      ──────────────────────────────────────
#
# Kotatko a Stenatko jsou sourozenci. Oba dědí od třídy Zviratko, ale
# navzájem od sebe nic nemají. Štěně mňoukat neumí:
#
#     rex.zamnoukej()
#     AttributeError: 'Stenatko' object has no attribute 'zamnoukej'
#
# Python hledal ve Stenatko, pak ve Zviratko. Do sourozence se nedívá.


# Když přidáš metodu rodiči, dostanou ji hned všichni potomci. Zvířátko
# se teď umí i vyspat:
class Zviratko:
    def __init__(self, jmeno):
        self.jmeno = jmeno

    def snez(self, jidlo):
        print(f"{self.jmeno}: Mňam, {jidlo} mi chutná.")

    def spi(self):
        print(f"{self.jmeno}: Chrrr.")


class Kotatko(Zviratko):
    def zamnoukej(self):
        print(f"{self.jmeno}: Mňau!")


class Stenatko(Zviratko):
    def zastekej(self):
        print(f"{self.jmeno}: Haf!")


micka = Kotatko("Micka")
rex = Stenatko("Rex")
micka.spi()                 # Micka: Chrrr.
rex.spi()                   # Rex: Chrrr.

# Metodu spi jsi napsala jednou a umí ji obě zvířátka. A kdybys přidala
# třetí druh, třeba Morce, umělo by ji taky, aniž bys ji psala znovu.
