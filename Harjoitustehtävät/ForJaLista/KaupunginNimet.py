kaupungit=[]
for i in range(5):
    syote = (input("Syötä kaupunki "+str(i+1)+": "))
    kaupungit.append(syote)

for x in kaupungit:
    print(x)