# cislo = input("Napiš číslo: ")
# try:
#     cislo = float(cislo)
#     soucet = cislo + 2
#     print("Součet je", soucet)
# except TypeError:
#     print("TypeError", cislo)
# except ValueError:
#     print("Uživatel nezadal číslo, zadal: ", cislo)
# print("Program běží dál.")

# cenik = {"rohlik": 2, "kniha": 60}
# try:
#     cislo = input("Napiš číslo: ")
#     cenik = {"rohlik": 2, "kniha": 60}
#     klic_v_ceniku = input("napis klic, co hledas: ")
#     cislo = float(cislo)
#     soucet = cislo + 2
#     print("Součet je", soucet)
#     print(cenik[klic_v_ceniku])
# except KeyError:
#     print("neexistuje v ceniku")
# except ValueError:
#     print("Uživatel nezadal číslo, zadal: ", cislo)
# print("Program dál pokračuje.")

class Ucet:
    def __init__(self, majitel, zustatek = 0):
        try:
            zustatek = int(zustatek)
        except ValueError:
            raise TypeError("Zustatek musi byt cislo.")
        if zustatek < 0:
            raise ValueError("Zustatek nemuze byt zaporny.")
        self.majitel = majitel
        self.zustatek = zustatek
    def __str__(self):
        return f"Ucet {self.majitel}: {self.zustatek} Kč"
    def odeber(self, odeber):
        self.zustatek = self.zustatek - odeber

anna_ucet = Ucet("Anna", -5)
print(anna_ucet)
anna_ucet.odeber(1000)
print(anna_ucet)