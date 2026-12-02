# ---------------------------------------------
#  Stejná otázka, různé odpovědi
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Na konci měsíce banka dělá uzávěrku:
#
# - běžnému účtu strhne poplatek 30 Kč,
# - spořicímu připíše úrok, poplatek nemá,
# - dětský je zadarmo, nestane se nic.
#
# Účty z minulé složky, zkrácené na to, co tu potřebuješ:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        return True


class SporiciUcet(Ucet):
    def pripis_urok(self):
        self.zustatek += self.zustatek * 2 // 100


class DetskyUcet(Ucet):
    def muze_vybrat(self, castka):
        return super().muze_vybrat(castka) and castka <= 500


ucty = [
    Ucet("Anna", 3000),
    SporiciUcet("Anna", 10000),
    DetskyUcet("Tomáš", 800),
]

# První nápad: projít seznam a u každého účtu se zeptat, co je zač.
for ucet in ucty:
    if isinstance(ucet, SporiciUcet):
        ucet.pripis_urok()
    elif isinstance(ucet, DetskyUcet):
        print("Dětský účet je zadarmo.")
    else:
        ucet.vyber(30)
    print(ucet)

#     ───────────────────────
#     Účet Anna: 2970 Kč
#     Účet Anna: 10200 Kč
#     Dětský účet je zadarmo.
#     Účet Tomáš: 800 Kč
#     ───────────────────────
#
# Funguje to, ale:
#
# - každý nový druh účtu znamená další elif, a to všude, kde se s účty
#   takhle pracuje,
# - záleží na pořadí. Kdyby první byla podmínka isinstance(ucet, Ucet),
#   platila by pro všechny účty, protože každý z nich je Ucet.
# - pravidla pro spořicí účet jsou zase rozházená mimo jeho třídu.


# Lepší je zeptat se každého účtu stejnou otázkou a nechat ho, ať
# odpoví po svém. Rodič dostane metodu uzaverka a každý potomek si ji
# přepíše. Metoda vrátí text, co se stalo, vypisuje až program:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vyber(self, castka):
        if not self.muze_vybrat(castka):
            return False
        self.zustatek -= castka
        return True

    def uzaverka(self):
        if self.vyber(30):
            return "poplatek 30 Kč"
        return "na poplatek nezbylo, banka ho odpustila"


class SporiciUcet(Ucet):
    def pripis_urok(self):
        urok = self.zustatek * 2 // 100
        self.zustatek += urok
        return urok

    def uzaverka(self):
        urok = self.pripis_urok()
        return f"úrok {urok} Kč"


class DetskyUcet(Ucet):
    def muze_vybrat(self, castka):
        return super().muze_vybrat(castka) and castka <= 500

    def uzaverka(self):
        return "zadarmo"


ucty = [
    Ucet("Anna", 3000),
    SporiciUcet("Anna", 10000),
    DetskyUcet("Tomáš", 800),
    Ucet("Jana", 10),
]

for ucet in ucty:
    co_se_stalo = ucet.uzaverka()
    print(f"{ucet} ({co_se_stalo})")

#     ──────────────────────────────────────────────────────────
#     Účet Anna: 2970 Kč (poplatek 30 Kč)
#     Účet Anna: 10200 Kč (úrok 200 Kč)
#     Účet Tomáš: 800 Kč (zadarmo)
#     Účet Jana: 10 Kč (na poplatek nezbylo, banka ho odpustila)
#     ──────────────────────────────────────────────────────────

# Cyklus teď neví a nemusí vědět, jaké druhy účtů v seznamu jsou.
# Každý objekt zavolá svou uzaverka, protože Python hledá metodu od
# třídy objektu. Když banka přidá nový druh účtu, napíše mu uzaverka
# a tenhle cyklus se nezmění.
#
# (Ukazuje to obrázek stejna_otazka.png.)
#
# Tomu se říká polymorfismus: stejné volání, a každý objekt udělá to
# svoje. Viděla jsi ho už dřív. len("ahoj") i len([1, 2, 3]) je stejná
# otázka a text i seznam na ni odpoví po svém.
