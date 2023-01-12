luvut =[]
while (True):
    syote = input("Syötä luku: ")
    if (syote == ""):
        break
    else:
        luvut.append(int(syote))
luvut.sort(reverse=True)
#print(luvut[1])
for i in range(5):
    print(luvut[i])



