import random
silmaluvut = []
summa = 0
print("Anna arpalukujen lukumäärä: ")
syote = int(input())
for i in range(syote):
    silmaluvut.append(random.randint(1,6))

for x in silmaluvut:
   # print("nopan arvo "+ str(x))
    summa += x
    print(summa)