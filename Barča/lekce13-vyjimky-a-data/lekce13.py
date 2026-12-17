#kontrola toho co vkládám
# cislo = input("napiš číslo ")
# try:
#     soucet = int(cislo) + 2
#     print("Součet je ", soucet)
# except TypeError:
#     print("Uživatel nezadal číslo, zadal: ", cislo)
# except ValueError:
#     print("Uživatel nezadal číslo 2, zadal: ", cislo)
# print("Program běží dál")

# cenik = {"rohlik": 2, "kniha": 60}
# try:
#     print(cenik["brambora"])
# except KeyError:
#     print("Klíč neexistuje")

# class Ucet:
#     def __init__(self, majitel, zustatek=0):
#         try:
#             zustatek = int(zustatek)
#             print("Zůstatek je číslo")
#         except ValueError:
#             raise TypeError("Zůstatek musí být číslo.")
#         if zustatek < 0:
#             raise ValueError("Zůstatek nesmí být záporný.")

#         self.majitel = majitel
#         self.zustatek = zustatek
    
#     def __str__(self):
#         return f"Ucet {self.majitel}: {self.zustatek} Kc"
    
#     def odeber(self, odeber):
#         self.zustatek = self.zustatek - odeber
    
# anna_ucet = Ucet("Anna", 1)
# print(anna_ucet)    
# anna_ucet.odeber(1000)
# print(anna_ucet)   
from pathlib import Path
slozka = Path(__file__).parent

with open(slozka / "ahoj2.txt", mode="w", encoding="utf-8") as soubor:
    for radek in range(0, 1001):
        print("Ahoj", file=soubor)

print("Hotovo")





