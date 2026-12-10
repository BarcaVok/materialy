# Řešení bonusu 1 – Přepsání a super()
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Kotě sní všechno. Mlsné kotě ne.
#
#    Třída Kotatko je hotová. Napiš jejího potomka MlsneKotatko:
#    - __init__ dostane jméno a oblíbené jídlo. Jméno nastaví přes
#      super(),
#    - přepíše snez: oblíbené jídlo sní jako každé kotě (zavolá
#      super().snez), jiné odmítne a zeptá se na oblíbené,
#    - přepíše zamnoukej: zamňouká jako každé kotě, ale ke zprávě vždycky
#      přidá „Mám hlad.“
#
#      Micka: Mňau! Ta váza spadla sama.
#      Micka: Mňam, granule.
#      Mlsoun: Mňau! Nuda. Mám hlad.
#      Mlsoun: Fuj, granule! Kde je losos?
#      Mlsoun: Mňam, losos.

class Kotatko:
    def __init__(self, jmeno):
        self.jmeno = jmeno

    def snez(self, jidlo):
        print(f"{self.jmeno}: Mňam, {jidlo}.")

    def zamnoukej(self, zprava):
        print(f"{self.jmeno}: Mňau! {zprava}")


class MlsneKotatko(Kotatko):
    def __init__(self, jmeno, oblibene):
        super().__init__(jmeno)
        self.oblibene = oblibene

    def snez(self, jidlo):
        if jidlo == self.oblibene:
            super().snez(jidlo)
        else:
            print(f"{self.jmeno}: Fuj, {jidlo}! Kde je {self.oblibene}?")

    def zamnoukej(self, zprava):
        super().zamnoukej(f"{zprava} Mám hlad.")


micka = Kotatko("Micka")
mlsoun = MlsneKotatko("Mlsoun", "losos")

micka.zamnoukej("Ta váza spadla sama.")
micka.snez("granule")
mlsoun.zamnoukej("Nuda.")
mlsoun.snez("granule")
mlsoun.snez("losos")

# Mlsné kotě nemusí vědět, jak přesně kotě mňouká nebo jí. Jen předá
# rodiči upravenou zprávu, nebo ho zavolá, když je jídlo to pravé.
