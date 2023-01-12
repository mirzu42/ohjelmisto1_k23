import random

satunnaisluku = random.randint(1, 10)

while (True):
    print("Arvaa luku: ")
    luku = int(input())
    if (luku==satunnaisluku):
        print("Oikein!")
        break
    elif (luku<satunnaisluku):
        print("Liian pieni arvaus!")
    elif(luku>satunnaisluku):
        print("Liian suuri arvaus!")
    else:
        print("???")
