class Zviratko:
    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.pocet_zivotu = 1
        self.hlad = 100
        print("Tvořím nové koťátko jménem " + self.jmeno)
    def snez(self, jidlo):
        self.hlad = self.hlad - 10
        print(jidlo + " mi moc chutná. Výsledný hlad " + str(self.hlad))
    def vydej_zvuk(self, zprava):
        print(self.jmeno + " říká " + zprava)

class Kotatko(Zviratko):
    def vfn(self):
        print("Vrrrrr.")
    def vydej_zvuk(self, zprava):
        super().vydej_zvuk(zprava)
        print("Mňáu.")
        self.energie = self.energie - 1
        

class Stenatko(Zviratko):
    def aport(self, vec):
        print(f"Aportuji {vec}")


mikes = Kotatko("Mikeš")
mikes.jmeno = "Mikes"
lira = Kotatko("Lira")

mikes.vydej_zvuk("Mám hlad")
rex = Stenatko("Rex")
rex.vydej_zvuk("Jsem hladovější.")
mikes.snez("Myš")
rex.snez("Granuli")
rex.snez("Klobása")
