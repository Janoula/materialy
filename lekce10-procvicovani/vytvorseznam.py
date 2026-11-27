pocet_radek = int(input("Kolik radek? "))
pocet_sloupcu = int(input("Kolik sloupcu? "))

tabulka = []
for radek in range(pocet_radek):
    radek = []
    for sloupec in range(pocet_sloupcu):
        radek.append(0)
    tabulka.append(radek)

print(tabulka)
tabulka[3][2] = 1

for radek in tabulka:
    for sloupec in radek:
        print(sloupec, end=" ")
    print()