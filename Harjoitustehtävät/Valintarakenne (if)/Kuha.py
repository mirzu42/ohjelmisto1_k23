print("Ilmoita kuhan pituus (cm): ")
kuhaPituus = float(input()) #koskaan ei tiedä mitä käyttäjä tekee joten parempi pelata varman päälle ja ottaa luku float arvona

if kuhaPituus < 37:
    vajaus = 37-kuhaPituus
    print("Heitä kuha takaisin järveen! Se on " + str(vajaus) +" cm liian lyhyt")

