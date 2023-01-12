while(True):

    print("Syötä luku: ")
    luku = float(input())
    if luku <0:
        break
    else:
        print(str(luku)+" on "+str(luku*2.54)+" tuumaa.")
