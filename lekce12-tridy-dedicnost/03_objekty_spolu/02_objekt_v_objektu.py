# ---------------------------------------------
#  Objekt, který má jiné objekty
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Účty s uzávěrkou z minulého souboru, zkrácené:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def uzaverka(self):
        if self.zustatek >= 30:
            self.zustatek -= 30


class SporiciUcet(Ucet):
    def uzaverka(self):
        self.zustatek += self.zustatek * 2 // 100


# V minulé lekci byly účty v seznamu a funkce najdi a nejbohatsi
# dostávaly ten seznam jako první parametr. Už víš, co to znamená:
# seznam a funkce, které s ním pracují, patří k sobě. Tak z nich
# udělej třídu.
#
# Banka není druh účtu. Banka účty MÁ. Proto od třídy Ucet nedědí,
# jen si účty drží v atributu, stejně jako košík z minulé lekce držel
# položky:
class Banka:
    def __init__(self, nazev):
        self.nazev = nazev
        self.ucty = []

    def __str__(self):
        radky = [f"Banka {self.nazev}"]
        for ucet in self.ucty:
            radky.append(f"  {ucet}")
        radky.append(f"Celkem: {self.celkem()} Kč")
        return "\n".join(radky)

    def zaloz(self, ucet):
        self.ucty.append(ucet)
        return ucet

    def najdi(self, majitel):
        for ucet in self.ucty:
            if ucet.majitel == majitel:
                return ucet
        return None

    def celkem(self):
        soucet = 0
        for ucet in self.ucty:
            soucet += ucet.zustatek
        return soucet

    def uzaverka(self):
        for ucet in self.ucty:
            ucet.uzaverka()


banka = Banka("Pyladies")
banka.zaloz(Ucet("Anna", 3000))
banka.zaloz(SporiciUcet("Petra", 10000))
banka.zaloz(Ucet("Jana", 10))

print(banka)
#     ──────────────────────
#     Banka Pyladies
#       Účet Anna: 3000 Kč
#       Účet Petra: 10000 Kč
#       Účet Jana: 10 Kč
#     Celkem: 13010 Kč
#     ──────────────────────

banka.uzaverka()
print(banka)
#     ──────────────────────
#     Banka Pyladies
#       Účet Anna: 2970 Kč
#       Účet Petra: 10200 Kč
#       Účet Jana: 10 Kč
#     Celkem: 13180 Kč
#     ──────────────────────

# Banka.uzaverka jen projde svoje účty a každému řekne „udělej
# uzávěrku“. Co přesně se stane, ví každý účet sám. Banka se o druhy
# účtů nestará. Tohle je ta samá myšlenka jako v minulém souboru, jen
# cyklus je teď schovaný v metodě banky.


# najdi vrací celý objekt účtu. S ním se dá dál pracovat jeho
# metodami a atributy:
petra = banka.najdi("Petra")
print(petra.zustatek)               # 10200

if banka.najdi("Eva") is None:
    print("Eva tu účet nemá.")      # Eva tu účet nemá.

# zaloz účet taky vrací, aby sis ho mohla rovnou uložit do proměnné:
eva = banka.zaloz(Ucet("Eva", 500))
print(eva)                          # Účet Eva: 500 Kč
print(banka.celkem())               # 13680


# Dvě věci, které jsou si podobné jen na první pohled:
#
# - dědičnost: SporiciUcet JE druh účtu. class SporiciUcet(Ucet)
# - objekt v objektu: Banka MÁ účty. self.ucty = []
#
# Když si nejsi jistá, které použít, zkus větu. „Spořicí účet je
# účet“ zní dobře. „Banka je účet“ nedává smysl, ale „banka má účty“
# ano.
#
# (Ukazuje to obrázek je_nebo_ma.png.)
