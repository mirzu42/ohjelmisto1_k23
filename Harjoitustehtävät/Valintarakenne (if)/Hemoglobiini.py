print ("Valitse: \n 1) Nainen \n 2) Mies")
sukupuoli = input()
if sukupuoli == str(1):

    print("Kirjoita hemoglobiini arvosi (g/l): ")
    arvo = input()
    if arvo >= str(176):
        print ("Hemoglobiinisi on korkealla!")
    elif arvo <=str(116):
        print("Hemoglobiinisi on alhaalla!")
    else:
        print("Hemoglobiininsi on normaali!")
elif sukupuoli == str(2):
    print("Kirjoita hemoglobiini arvosi (g/l): ")
    arvo2 = input()
    if arvo2 >= str(196):
        print("Hemoglobiinisi on korkealla!")
    elif arvo2 <= str(133):
        print("Hemoglobiinisi on alhaalla!")
    else:
        print("Hemoglobiininsi on normaali!")
else:
    print("Virheellinen valinta!")