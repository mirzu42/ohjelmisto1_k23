kauttajatunnus = "python"
pw = "rules"
#loginSuccess = False

i = 0
while (i<=5):
    print ("Anna käyttäjätunnus: ")
    syote1 = str(input())
    print("Anna salasana: " )
    syote2 = str(input())
    if (syote1!=kauttajatunnus) or (syote2!= pw):
        print("Pääsy evätty")
        i+=1
    else:
        print("Tervetuloa!")
        break
