import random
print("Kuinka monta tahkoa nopassa on? ") #tämä varmaankin tarkoittaa maksimisilmälukua
tahkojenLukumaara=int(input())
def heita_noppaa(tahkot):
    luku = random.randint(1,tahkot)
    print(luku)
    return luku

while (True):
    if (heita_noppaa(tahkojenLukumaara)==tahkojenLukumaara):
        break
    else:
        continue