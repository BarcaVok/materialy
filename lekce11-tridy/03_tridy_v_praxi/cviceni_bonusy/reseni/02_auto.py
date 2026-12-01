# Řešení bonusu 2 – Třídy v praxi
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Auto:
#    - __init__ dostane model, objem nádrže v litrech a spotřebu
#      v litrech na 100 km. Nádrž je na začátku prázdná a najeto je 0 km,
#    - metoda natankuj dostane litry. Víc, než se do nádrže vejde,
#      nenatankuje a napíše, kolik se vešlo,
#    - metoda jed dostane kilometry. Když benzín nestačí, auto ujede,
#      kolik může, a napíše, po kolika kilometrech benzín došel. Ujeté
#      kilometry přičte k najetým,
#    - __str__ vrátí model, benzín v nádrži a najeté kilometry.
#
#    Pomůže ti min z lekce 3: auto ujede menší z čísel „kolik chceš“
#    a „na kolik stačí benzín“.
#
#      Fabia: 0.0 l, najeto 0 km
#      Do nádrže se vešlo jen 40 l.
#      Fabia: 25.0 l, najeto 300 km
#      Benzín došel po 500 km.
#      Fabia: 0.0 l, najeto 800 km
#
#    Fabia má nádrž 40 l a spotřebu 5 l na 100 km. Tankuje se 50 l, pak
#    jede 300 km a pak 1000 km.


class Auto:
    def __init__(self, model, nadrz, spotreba):
        self.model = model
        self.nadrz = nadrz
        self.spotreba = spotreba
        self.palivo = 0
        self.najeto = 0

    def __str__(self):
        return f"{self.model}: {self.palivo:.1f} l, najeto {self.najeto:.0f} km"

    def natankuj(self, litry):
        volno = self.nadrz - self.palivo
        if litry > volno:
            print(f"Do nádrže se vešlo jen {volno:.0f} l.")
            litry = volno
        self.palivo += litry

    def jed(self, km):
        dojezd = self.palivo * 100 / self.spotreba
        ujeto = min(km, dojezd)
        if ujeto < km:
            print(f"Benzín došel po {ujeto:.0f} km.")
        self.palivo -= ujeto * self.spotreba / 100
        self.najeto += ujeto


fabia = Auto("Fabia", 40, 5)
print(fabia)

fabia.natankuj(50)
fabia.jed(300)
print(fabia)

fabia.jed(1000)
print(fabia)
