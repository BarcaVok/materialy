# Bonus 1 – Třídy v praxi
# Doplň kód pod zadání a soubor spusť (Run).

# Kočka má devět životů. Napiš třídu Kocka:
#    - __init__ dostane jméno, životů je na začátku 9,
#    - metoda je_ziva vrátí True, když má kočka aspoň jeden život,
#    - metoda zamnoukej vypíše jméno a "Mňau!". Mrtvá kočka nemňouká,
#    - metoda uber_zivot ubere jeden život. Mrtvé kočce už nic neubere
#      a napíše "Mrtvou kočku už nic nebolí.",
#    - metoda snez dostane jídlo. Ryba vrátí jeden život, ale nikdy víc
#      než 9 a mrtvé kočce ne. Jiné jídlo životy nemění,
#    - __str__ vrátí jméno a počet životů, u mrtvé kočky "Micka (mrtvá)".
#
#    Vyzkoušej to:
#
#      Micka: Mňau!
#      Micka: 9 životů
#      Micka: 7 životů
#      Micka: 8 životů
#      Micka: 8 životů
#      Micka (mrtvá)
#      Mrtvou kočku už nic nebolí.
#
#    Kočka zamňoukala, ubraly se dva životy, ryba jeden vrátila, myš nic.
#    Pak kočka osmkrát přišla o život a umřela. Další rána už nic
#    neubrala a mňoukat se mrtvá kočka nepokusila.
