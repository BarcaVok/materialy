# Tahák – Lekce 11: Třídy

Rychlý přehled toho, co jsme se naučili. Klidně si ho vytiskni na A4.

## Proč třída

Slovník drží jen data. Třída je vlastní typ: data i funkce, které s nimi
pracují, na jednom místě.

- každý objekt má všechny údaje od vytvoření,
- pravidla jsou napsaná jednou, v metodách,
- kdo objekt používá, volá metody a nemusí vědět, jak vypadá uvnitř
  (zapouzdření).

## Třída a instance

```python
type("ahoj")                # <class 'str'>   třída = popis typu
int("42")                   # zavolání třídy vytvoří nový objekt
```

Třída je jako formulář, instance (objekt) jako jeden vyplněný formulář.
Třída je jedna, instancí kolik chceš a každá má svoje data.

## Třída

```python
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel          # atribut = údaj objektu
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return castka > 0 and castka <= self.zustatek

    def vyber(self, castka):
        if not self.muze_vybrat(castka):    # jiná metoda téhož objektu
            return False
        self.zustatek -= castka
        return True


anna = Ucet("Anna", 1000)       # Python zavolá __init__
anna.vyber(300)                 # self je anna
print(anna)                     # Účet Anna: 700 Kč   Python zavolá __str__
anna.zustatek                   # 700   atribut se čte přes tečku
```

- Název třídy velkým písmenem: `Ucet`, `SporiciUcet`.
- **`self` je objekt před tečkou.** Každá metoda ho má jako první
  parametr. Při volání ho nepíšeš, dosadí ho Python.
- Uvnitř metody je atribut vždycky `self.zustatek`, metoda
  `self.muze_vybrat(...)`.
- `__init__` je konstruktor: připraví data nového objektu. Atribut
  nemusí přijít z parametru: `self.polozky = []`.
- `__str__` text **vrací**, nevypisuje.
- Data objektu měň jeho metodami. Python ti `anna.zustatek = -5000`
  nezakáže, ale obejdeš tím pravidla třídy.

## Metoda a druhý objekt

```python
def preved(self, komu, castka):
    if not self.vyber(castka):      # z účtu před tečkou
        return False
    komu.vloz(castka)               # na druhý účet, jeho metodou
    return True

anna.preved(petra, 400)             # self je anna, komu je petra
```

## Objekty v seznamu

```python
ucty = [Ucet("Anna", 1000), Ucet("Petra", 250)]

celkem = 0
for ucet in ucty:
    print(ucet)
    celkem += ucet.zustatek
```

Seznam drží ty samé objekty, ne kopie. Metoda zavolaná na `ucty[0]`
změní účet, ať se k němu dostaneš jakkoli.

## Slovník, nebo třída?

- **slovník:** jen data, se kterými se nic zvláštního neděje (záznam
  o hostovi, ceník)
- **třída:** k datům patří pravidla nebo víc funkcí (účet, sál v kině,
  košík)

Když píšeš funkce, které všechny dostávají ten samý slovník jako první
parametr, je to signál pro třídu.

## Časté chyby

| Hláška | Co se většinou stalo |
|---|---|
| `takes 0 positional arguments but 1 was given` | metodě chybí `self` v závorce |
| `NameError: name 'zustatek' is not defined` | v metodě chybí `self.` před atributem nebo metodou |
| `__init__() missing 1 required positional argument` | při vytvoření objektu chybí argument |
| `Ucet() takes no arguments` | `__init__` je napsaný špatně, třeba `_init_` s jedním podtržítkem |
| `AttributeError: 'Ucet' object has no attribute 'zustatk'` | překlep v názvu, nebo atribut nikdo nenastavil (chybí `self.` v `__init__`) |
| `<__main__.Ucet object at 0x...>` | třída nemá `__str__` |
| `__str__ returned non-string (type NoneType)` | v `__str__` je `print` místo `return` |
