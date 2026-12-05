# Řešení bonusu 1 – Dědičnost
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Dědit se dá i od potomka. Ovčák je druh psa a pes je druh zvířátka.
#
#    Napiš tři třídy:
#    - Zviratko má jméno a metodu snez, která dostane jídlo a vypíše,
#      že zvířátku chutná,
#    - Pes dědí od třídy Zviratko a má metodu zastekej,
#    - Ovcak dědí od třídy Pes a má metodu zazen, která dostane počet
#      ovcí a vypíše, kolik jich ovčák zahnal.
#
#    Vytvoř ovčáka Bena a zavolej na něm všechny tři metody. Pak
#    vytvoř obyčejného psa Rexe a pro oba vypiš, jestli jsou instance
#    tříd Zviratko, Pes a Ovcak:
#
#      Ben: Mňam, kost mi chutná.
#      Ben: Haf!
#      Ben zahnal 12 ovcí.
#      Ben je Zviratko: True, Pes: True, Ovcak: True
#      Rex je Zviratko: True, Pes: True, Ovcak: False
#
#    Nakresli si strom tříd jako ve výkladu „Kde Python hledá metodu“.
#    Ve kterých třídách Python postupně hledá metodu snez, když ji
#    zavoláš na Benovi? Odpověz komentářem pod kódem.


class Zviratko:
    def __init__(self, jmeno):
        self.jmeno = jmeno

    def snez(self, jidlo):
        print(f"{self.jmeno}: Mňam, {jidlo} mi chutná.")


class Pes(Zviratko):
    def zastekej(self):
        print(f"{self.jmeno}: Haf!")


class Ovcak(Pes):
    def zazen(self, ovci):
        print(f"{self.jmeno} zahnal {ovci} ovcí.")


def vypis_druhy(zvire):
    print(
        f"{zvire.jmeno} je Zviratko: {isinstance(zvire, Zviratko)}, "
        f"Pes: {isinstance(zvire, Pes)}, "
        f"Ovcak: {isinstance(zvire, Ovcak)}"
    )


ben = Ovcak("Ben")
ben.snez("kost")
ben.zastekej()
ben.zazen(12)

rex = Pes("Rex")
vypis_druhy(ben)
vypis_druhy(rex)

#         ─────────────────────────────
#         Zviratko       __init__, snez
#           ↑
#         Pes            zastekej
#           ↑
#         Ovcak          zazen
#         ─────────────────────────────
#
# ben.snez hledá Python nejdřív v Ovcak, pak v Pes a nakonec
# ve Zviratko, kde ji najde. Ovčák je pes i zvířátko, ale obyčejný pes
# není ovčák.
