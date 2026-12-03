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

def zobraz(sal):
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

def rezervace(sal):
    while True:
        jmeno = input("Rezervace na jméno: ").strip
        rada = (input("Zadej číslo řady: "))
        misto = (input("Zadej číslo místa: "))
        if rada.isdigit() and misto.isdigit() and jmeno is not None:
            rada = int(rada)
            misto = int(misto)
            sal[rada][misto] = jmeno
            print("Zarezervováno.")
        elif jmeno is None:
            print("Zadej jméno: ")
            continue
        else:
            print("Řada i místo musejí být číslo")
            continue
        return sal

zobraz(sal)
rezervace(sal)
zobraz(sal)


# sal[1][2] = "Anna"
# sal[1][3] = "Petra"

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

vytvor_sal(RAD,MIST)
zobraz(sal)
rezervace(sal)
zobraz(sal)
