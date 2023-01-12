
nimet = set()
while (True):
    nimi = input("Anna nimi: ")
    if (nimi==""):
        break
    if (nimi in nimet):
        print("Aiemmin syötetty nimi\n")
    else:
        nimet.add(nimi)
        print ("Uusi nimi\n")

for i in nimet:
    print(i)