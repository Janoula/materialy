# Cvičení 2 – Třída a instance
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Film. Konstruktor dostane název, rok a hodnocení
#    v procentech a uloží je do atributů.
#
#    Pak vytvoř dva filmy a vypiš, který má lepší hodnocení a kolik let
#    je mezi nimi:
#
#      Lepší hodnocení má Pelíšky (90 %).
#      Mezi filmy je 8 let.
#
#    Pelíšky jsou z roku 1999 s hodnocením 90 %, Vratné lahve z roku
#    2007 s hodnocením 79 %.

class Film:
    def __init__(self, nazev, rok, hodnoceni):
        self.nazev = nazev
        self.rok = rok
        self.hodnoceni = hodnoceni

pelisky = Film("Pelíšky", 1999, 90)
vratne_lahve = Film("Vratné lahve", 2007, 79)
if pelisky.hodnoceni > vratne_lahve.hodnoceni:
    lepsi = pelisky.nazev
else:
    lepsi = vratne_lahve.nazev
print(f"Lepší hodnocení má {lepsi} ({lepsi.hodnoceni})")

