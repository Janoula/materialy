# x = "5"
# print(type(x))
# y = 5
# print(type(y))


class Osoba:
    def __init__(self, jmeno, datum, pohlavi, hmotnost):
        self.jmeno = jmeno.capitalize()
        self.datum_narozeni = datum
        self.pohlavi = pohlavi
        self.hmotnost = hmotnost
    def __str__(self):
        return f"Osoba se jmenuje {self.jmeno}, narodila se {self.datum_narozeni} a váží {self.hmotnost}."
    def predstaveni(self):
        print(f"Jmenuji se {self.jmeno}.")
    def priber(self, prirustek):
        if prirustek >= 0:
            self.hmotnost += prirustek
        else:
            print("Přírůstek musí být kladný.")
    def vaha(self, jednotky):
        if jednotky == "kg":
            return self.hmotnost / 1000
        elif jednotky == "g":
            return self.hmotnost
        else:
            print("Jednotky musí být v kilogramech nebo gramech. Vracím gramy.")
            return self.vaha("g")
    def zvaz(self):
        print(f"{self.jmeno} váží {self.vaha('g')} gramů.")

class Mazlicek:
    def __init__(self, jmeno, zvire, majitel):
        self.jmeno = jmeno
        self.zvire = zvire
        self.majitel = majitel
    def darovat(self, novy_majitel):
        self.majitel = novy_majitel
    def __str__(self):
        return f"Jsem {self.zvire} jmenem {self.jmeno} a můj majitel je {self.majitel.jmeno}."



class ZnamaOsoba:
    def __init__(self, jmeno, umelecke_jmeno, jmeni, art):
        self.jmeno = jmeno
        self.umelecke_jmeno = umelecke_jmeno.upper
        self.jmeni = str(jmeni)+" mil. CZK"
        self.art = art

platon = Osoba("Platon", "21.1.2025", "M", 3770)
alexandr = Osoba("alexandr", "21.4.2023", "M", 4100)
molly = Mazlicek("Molly", "kočka", platon)
ben = Mazlicek("Ben", "pes", alexandr)
print(platon.datum_narozeni)
print(alexandr.jmeno)
print(molly)

platon.predstaveni()
alexandr.predstaveni()
platon.priber(1000)
platon.zvaz()
print(platon)

# lucie_bila = ZnamaOsoba("Hana Zaňáková", "Lucie Bílá", 25, "zpěv")
# print(lucie_bila.jmeni)
