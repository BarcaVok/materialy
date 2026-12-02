# Tahák – Lekce 12: Třídy II a dědičnost

Rychlý přehled toho, co jsme se naučili. Klidně si ho vytiskni na A4.

## Dědičnost

```python
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vloz(self, castka):
        ...


class SporiciUcet(Ucet):            # SporiciUcet dědí od Ucet
    def pripis_urok(self):          # jen to, co je nové
        self.zustatek += self.zustatek * 2 // 100


sporeni = SporiciUcet("Anna", 10000)    # __init__ zdědil od Ucet
sporeni.vloz(500)                       # vloz taky
sporeni.pripis_urok()                   # a tohle má navíc
```

- **Rodič** (předek, nadtřída) je `Ucet`, **potomek** (podtřída) je
  `SporiciUcet`.
- Potomek umí všechno, co rodič, a k tomu svoje. Rodič o potomcích
  nic neví.
- Společný kód je jen jednou, v rodiči. Změna v rodiči platí pro
  všechny potomky.
- Rodič musí být v souboru napsaný nad potomkem.

## Kde Python hledá metodu

Od třídy **objektu před tečkou** nahoru k rodiči. Vezme první, kterou
najde.

```
object            __str__ a další, které umí každý objekt
  ↑
Ucet              __init__, __str__, muze_vybrat, vloz, vyber
  ↑
DetskyUcet        muze_vybrat
```

`tomas.vyber(800)`: `vyber` najde v `Ucet`. Ta volá
`self.muze_vybrat(...)` a Python hledá **znovu od třídy objektu**,
takže najde tu z `DetskyUcet`.

```python
type(sporeni)                   # <class '__main__.SporiciUcet'>
isinstance(sporeni, Ucet)       # True   spořicí účet je druh účtu
isinstance(Ucet("Eva"), SporiciUcet)    # False
```

## Přepsání metody a super()

```python
class DetskyUcet(Ucet):
    def __init__(self, majitel, zustatek=0, limit=500):
        super().__init__(majitel, zustatek)     # o tohle se postará rodič
        self.limit = limit                      # tohle je navíc

    def muze_vybrat(self, castka):              # přepsaná metoda
        return super().muze_vybrat(castka) and castka <= self.limit

    def __str__(self):
        return f"{super().__str__()}, limit {self.limit} Kč"
```

| Potomek metodu… | Co se stane |
|---|---|
| nenapíše | použije se rodičova |
| napíše | použije se jeho, rodičova se nezavolá |
| napíše a zavolá `super().metoda(...)` | udělá se obojí |

- Má-li potomek vlastní `__init__`, skoro vždycky na začátku volá
  `super().__init__(...)` se vším, co rodič potřebuje.
- `self` se do `super().metoda(...)` nepíše.

## Stejná otázka, různé odpovědi (polymorfismus)

```python
for ucet in ucty:
    ucet.uzaverka()     # každý účet udělá svou uzávěrku
```

Místo `if isinstance(...)` v cyklu dej každé třídě metodu se stejným
jménem. Cyklus se pak nemusí měnit, když přibude nový druh.

## Objekt, který má jiné objekty

```python
class Banka:
    def __init__(self, nazev):
        self.nazev = nazev
        self.ucty = []              # banka MÁ účty

    def zaloz(self, ucet):
        self.ucty.append(ucet)
```

## Dědit, nebo ne?

- **JE druh** → dědičnost: spořicí účet je účet, kotě je zvířátko.
- **MÁ** → atribut: banka má účty, košík má položky.
- Nedědit jen kvůli jedné metodě. Strom tříd drž nízký.
- Začni bez dědičnosti. Až uvidíš dvě podobné třídy, přesuň společné
  do rodiče.

Prázdná třída potřebuje aspoň `pass`:

```python
class Ryba(Zvire):
    pass
```

## Časté chyby

| Hláška | Co se většinou stalo |
|---|---|
| `AttributeError: 'SporiciUcet' object has no attribute 'zustatek'` | potomek má vlastní `__init__` a nezavolal `super().__init__(...)` |
| `__init__() missing 1 required positional argument` | `super().__init__()` bez argumentů, které rodič potřebuje |
| `descriptor '__init__' requires a 'super' object` | `super` bez závorek |
| `SporiciUcet() takes no arguments` | za názvem třídy chybí `(Ucet)` |
| `NameError: name 'Ucet' is not defined` | rodič je v souboru pod potomkem, nebo překlep v jeho názvu |
| `AttributeError: 'Ucet' object has no attribute 'pripis_urok'` | metodu má jen potomek, ne rodič |
| `RecursionError` | v přepsané metodě `self.metoda()` místo `super().metoda()` |
| nic nespadne, ale přepsaná metoda se nezavolá | překlep v názvu přepsané metody, nebo objekt vytvořený z rodiče místo z potomka |
