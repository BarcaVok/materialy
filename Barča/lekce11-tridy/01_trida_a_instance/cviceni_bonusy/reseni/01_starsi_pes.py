# Řešení bonusu 1 – Třída a instance
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Pes. Konstruktor dostane jméno a věk. Rasa je nepovinná,
#    když ji nikdo nezadá, je "kříženec".
#
#    Pak napiš funkci nacti_psa. Zeptá se na jméno a věk psa a vrátí
#    nový objekt Pes. Na věk se ptá znovu, dokud nedostane číslo, jako
#    nacti_cislo v kině v lekci 10.
#
#    Načti dva psy a vypiš, který je starší:
#
#      Jméno psa: Rex
#      Věk: tři
#      Napiš věk číslem.
#      Věk: 3
#      Jméno psa: Bára
#      Věk: 7
#      Starší je Bára (kříženec), 7 let.


class Pes:
    def __init__(self, jmeno, vek, rasa="kříženec"):
        self.jmeno = jmeno
        self.vek = vek
        self.rasa = rasa


# Funkce může vrátit objekt, stejně jako vracela seznam nebo slovník.
def nacti_psa():
    jmeno = input("Jméno psa: ").strip()
    while True:
        odpoved = input("Věk: ").strip()
        if odpoved.isdigit():
            return Pes(jmeno, int(odpoved))
        print("Napiš věk číslem.")


prvni = nacti_psa()
druhy = nacti_psa()

if prvni.vek > druhy.vek:
    starsi = prvni
else:
    starsi = druhy

print(f"Starší je {starsi.jmeno} ({starsi.rasa}), {starsi.vek} let.")
