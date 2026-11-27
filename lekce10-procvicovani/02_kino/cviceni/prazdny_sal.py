def vytvor_sal(rad, sedadel):
    sal = []
    for rada in range(rad):
        rada = []
        for sedadlo in range(sedadel):
            rada.append(None)
        sal.append(rada)
    print(sal)


vytvor_sal(5,5)
vytvor_sal(4,2)

# Napiš funkci `zobraz`, která sál vypíše. Nad místy jsou jejich čísla a každá
# řada má svůj řádek. Zatím je všechno volné, takže každé místo se vypíše jako
# tečka.

# Zarovnání stačí pro sál s nejvýš 9 řadami a 9 místy v řadě. Dvouciferná čísla
# by sloupce posunula.
 
def zobraz():
    for r, rada in enumerate(sal):
        for s, sedadlo in enumerate(sedadel):
            print(r, rada)
        print(s, sedadlo)

def vytvor_sal(rad, sedadel):
    sal = []
    for rada in range(rad):
        rada = []
        for sedadlo in range(sedadel):
            rada.append(None)
        sal.append(rada)
    return sal

sedadel = int(input("Kolik sedadel? "))
rad = int(input("Kolik řad? "))

sal = vytvor_sal(rad, sedadel)

sal[1][2] = "Anna"
sal[1][3] = "Petra"
print(" " * 8, end="")
for i in range(sedadel):
    print(i, end=" ")
print()
for i, rada in enumerate(sal):
    print(f"Řada{i:>3} ", end="")
    for sedadlo in rada:
        if sedadlo is None:
            print(".", end=" ")
        else:
            print("X", end=" ")
    print()

def nacti_cislo(TEXT, pocet):
    while True:
        vypis_sal(sal)
        print("Rezervace: ")
        jmeno = input("Zadej své jméno: ")
        rada = int(input("Rada: "))
        sloupec = int(input("Sloupec"))

        if rada < 0 or sloupec < 0 or rada > RAD or sloupec > MIST:
            continue
        sal[rada][sloupec] = jmeno
        print("Zarezervováno.")

RAD = 5
MIST = 8

rada = nacti_cislo("Řada: ", RAD)
misto = nacti_cislo("Místo: ", MIST)
print(f"Vybrala sis řadu {rada}, místo {misto}.")