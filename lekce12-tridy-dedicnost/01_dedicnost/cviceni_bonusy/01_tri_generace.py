# Bonus 1 – Dědičnost
# Doplň kód pod zadání a soubor spusť (Run).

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
