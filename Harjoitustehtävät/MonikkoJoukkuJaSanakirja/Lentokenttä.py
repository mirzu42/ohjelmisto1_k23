lentokentta= {"AGAF":"Afutara Airport",
        "AGGR":"Rennell/Tingoa Airport",
        "ANYN":"Nauru International Airport",
        "AYIQ":"Losuia Airport",
        "CYAZ":"Tofino/Long Beach Airport",
        "EFHK":"Helsinki-Vantaa Airport"
        }
while (True):
    print("Valitse haluatko syöttää uuden lentoaseman, hakea tietoja vai lopettaa")
    valinta = int(input("1) Lisätä uuden lentoaseman\n2) hakea tietoja\n3) lopettaa\n"))
    if valinta==3:
        break
    elif valinta==1:
        icao=input(("Anna ICAO: "))
        asemanNimi = input("Anna aseman nimi: ")
        lentokentta[icao] = asemanNimi
    elif valinta == 2:
        icao=input("Anna ICAO: ")
        if icao in lentokentta:
            print(f"{icao} on {lentokentta[icao]}\n")
        else:
            print("Virheellinen ICAO.\n")



