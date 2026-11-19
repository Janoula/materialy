basnicka = "Skakal pes pres oves a zelenou louku"
basnicka = basnicka.lower()
pocet_pismen = {}

for pismeno in basnicka:
    if pismeno in ".,;: ":
        continue
    elif pismeno not in pocet_pismen:
        pocet_pismen[pismeno] = 1
    else:
        pocet_pismen[pismeno] = pocet_pismen[pismeno] + 1

for pismeno in pocet_pismen.items():
    print(pismeno)
