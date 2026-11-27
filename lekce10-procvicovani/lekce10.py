teploty = [[12, 14, 11, 9, 10, 13, 15], [8, 7, 9, 11, 15, 16, 8]]

# print(teploty)
# print(teploty[0][3])

# nejvyssi = teploty[0][0]
# nejvyssi_tyden = 0
# nejvyssi_den = 0
# i = 0
# for tyden in teploty:
#     j = 0
#     for den in tyden:
#         if den in tyden:
#             if den > nejvyssi:
#                 nejvyssi = den
#                 nejvyssi_tyden = i
#                 nejvyssi_den = j
#             j = j + 1
#         i = i + 1
# print(nejvyssi, nejvyssi_tyden, nejvyssi_den)

# Find how enumerate works. Goes through the list and numbers the item.

nejvyssi = teploty[0][0]
nejvyssi_tyden = 0
nejvyssi_den = 0

for i, tyden in enumerate(teploty):
    for j, den in enumerate(tyden):
        if den > nejvyssi:
            nejvyssi = den
            nejvyssi_tyden = i
            nejvyssi_den = j

print(nejvyssi, nejvyssi_tyden, nejvyssi_den)

seznam = ["A", "B", "C"]
for i, prvek in enumerate(seznam):
    print(i, prvek)


nejvyssi = teploty[0][0]
nejvyssi_tyden = 0
nejvyssi_den = 0
i = 0
for tyden in teploty:
    j = 0
    for den in tyden:
        if den > nejvyssi:
            nejvyssi = den
            nejvyssi_tyden = i
            nejvyssi_den = j
        j = j + 1
    i = i + 1
print(nejvyssi, nejvyssi_tyden, nejvyssi_den)

# 2. verze 
nejvyssi = teploty[0][0]
nejvyssi_tyden = 0
nejvyssi_den = 0
for i, tyden in enumerate(teploty):
    for j, den in enumerate(tyden):
        if den > nejvyssi:
            nejvyssi = den
            nejvyssi_tyden = i
            nejvyssi_den = j
       
print(nejvyssi, nejvyssi_tyden, nejvyssi_den)

for i, prvek in enumerate("Ahoj"):
    print(i, prvek)

    
# PetraVidnerova


# APP
#  — 18:34
# pocet_radek = int(input("Kolik radek? ")) 
# pocet_sloupcu = int(input("Kolik sloupcu? "))

# tabulka = []
# for radek in range(pocet_radek):
#     radek = []
#     for sloupec in range(pocet_sloupcu):
#         radek.append(0)
#     tabulka.append(radek)

# print(tabulka)

# tabulka[3][2] = 1

# for radek in tabulka:
#     for sloupec in radek:
#         if sloupec == 0:
#             print(".", end=" ")
#         elif sloupec == 1:
#             print("X", end=" ")
#     print()