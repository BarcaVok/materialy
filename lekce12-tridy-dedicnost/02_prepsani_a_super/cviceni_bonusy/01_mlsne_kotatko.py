# Bonus 1 – Přepsání a super()
# Doplň kód pod zadání a soubor spusť (Run).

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
