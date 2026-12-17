# Řešení cvičení 1 – Výjimky
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# V lekci 10 jsi psala funkci nacti_cislo, která se ptá, dokud
#    nedostane číslo. Kontrolovala ho metodou isdigit, a tak záporné
#    číslo neprošlo.
#
#    Napiš funkci nacti_cislo(otazka), která se ptá znovu a znovu,
#    dokud odpověď nejde převést na int. Použij try a except. Vrátí
#    celé číslo, klidně i záporné.
#
#    Vyzkoušej ji na teplotě:
#
#      Kolik je venku stupňů? zima
#      To není celé číslo, zkus to znovu.
#      Kolik je venku stupňů? -5
#      Venku je -5 °C, vezmi si čepici.
#
#    Když je víc než 0 °C, napiš "Venku je 12 °C." bez čepice.


def nacti_cislo(otazka):
    while True:
        odpoved = input(otazka)
        try:
            return int(odpoved)
        except ValueError:
            print("To není celé číslo, zkus to znovu.")


# return uvnitř try funkci rovnou ukončí. Když int spadne, return se
# neprovede a cyklus se zeptá znovu.

stupne = nacti_cislo("Kolik je venku stupňů? ")
if stupne > 0:
    print(f"Venku je {stupne} °C.")
else:
    print(f"Venku je {stupne} °C, vezmi si čepici.")
