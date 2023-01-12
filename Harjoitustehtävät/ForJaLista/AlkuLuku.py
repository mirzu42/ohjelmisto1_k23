
luku = int(input ("Syötä luku: "))
if luku>1:
    for i in range (2, int(luku/2)+1):
        if luku%i==0:
            print("Luku ei ole alkuluku.")
            break
        else:
            print ("Luku on alkuluku!")
            break
else:
    print("Luku ei ole alkuluku.")