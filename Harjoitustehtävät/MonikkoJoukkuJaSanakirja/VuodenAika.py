#kuukaudet = ["Tammikuu", "Helmikuu", "Maaliskuu", "Huhtikuu","Toukokuu", "Kesäkuu", "Heinäkuu", "Elokuu", "Syyskuu", "Lokakuu", "Marraskuu", "Joulukuu"]
vuodenajat = ["Talvi", "Kevät", "Kesä", "Syksy"]
index = int(input("Syötä kuukauden järjestysnumero (1-12)"))
#mahdollisesti väärällä tavalla tehty?
if index == 12 or index ==1 or index == 2:
    print(vuodenajat[0])
if index == 3 or index == 4 or index == 5:
    print(vuodenajat[1])
if index == 6 or index == 7or index == 8:
    print(vuodenajat[2])
if index == 9 or index == 10 or index == 11:
    print(vuodenajat[3])