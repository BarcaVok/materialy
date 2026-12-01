# Bonus 2 – Třídy v praxi
# Doplň kód pod zadání a soubor spusť (Run).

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
