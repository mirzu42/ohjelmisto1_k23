import random

def heita_noppaa():
    luku = random.randint(1,6)
    print(luku)
    return luku

while (True):
    if (heita_noppaa()==6):
        break
    else:
        continue