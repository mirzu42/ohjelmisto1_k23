pienin= 2147483647
suurin =0
while (True):
    print("Syötä luku: ")
    luku = input()
    #if (luku.isdigit()):
        #if (float(luku)<pienin):
           # pienin = float(luku)
    if (luku == ""):
        print("Pienin luku: " + str(pienin))
        print("Suurin luku: "+ str(suurin))
        break
    else:

        if float(luku) < pienin:
            pienin = float(luku)
        elif float(luku) > suurin:
            suurin=float(luku)
