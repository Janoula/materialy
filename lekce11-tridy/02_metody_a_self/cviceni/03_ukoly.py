# Cvičení 3 – Metody a self
# Doplň kód pod zadání a soubor spusť (Run).

# Napiš třídu Ukol pro seznam úkolů:
#    - __init__ dostane název úkolu. Nový úkol není hotový, takže
#      atribut hotovo je na začátku False. Ten nepřichází z parametru,
#      __init__ ho nastaví sám,
#    - metoda splnit označí úkol jako hotový,
#    - metoda vypis vypíše úkol s [x], když je hotový, jinak s [ ].
#
#    Vytvoř tři úkoly, jeden splň a všechny vypiš:
#
#      [ ] nakoupit
#      [x] zavolat babičce
#      [ ] uklidit kuchyň

class Ukol:
    def __init__(self, nazev):
        self.nazev = nazev
        hotovo = False
        self.hotovo = hotovo
    def splnit(self):
        self.hotovo = True
    def vypis(self):
        if self.hotovo == False:
            print(f"[ ] {self.nazev}")
        else:
            print(f"[x] {self.nazev}")

nakoupit = Ukol("nakoupit")
zavolat = Ukol("zavolat babičce")
uklid = Ukol("uklidit kuchyň")

zavolat.splnit()
nakoupit.vypis()
zavolat.vypis()
uklid.vypis()
        
