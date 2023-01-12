import mysql.connector
yhteys = mysql.connector.connect(
         host="127.0.0.1",
         port= 3306,
         database="flight_game",
         user="root",
         password="root1234",
         autocommit=True
         )

#select type,name,iso_country from airport where iso_country= "FI"
hakuTulokset = []
def haeMaakoodilla(maakoodi):
    sql="select type,name,iso_country from airport where iso_country= '"+maakoodi+"'"
    kursori=yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    if kursori.rowcount>0:
        for rivi in tulos:
            hakuTulokset.append(rivi[0])
pieniaKenttia, keskikokoisiaKenttia, suuriaKenttia, helikopteriKenttia, suljettujaKenttia= (0,0,0,0,0)

maakoodi= input("Anna maakoodi: ")

haeMaakoodilla(maakoodi)
for i in hakuTulokset:
    if i=="small_airport":
        pieniaKenttia+=1
    elif i=="medium_airport":
        keskikokoisiaKenttia+=1
    elif i=="large_airport":
        suuriaKenttia+=1
    elif i=="heliport":
        helikopteriKenttia+=1
    elif i=="closed":
        suljettujaKenttia+=1

print(f"Pieniä kenttiä on {pieniaKenttia}, keskikokoisia kenttiä on {keskikokoisiaKenttia}, suuria kenttiä on {suljettujaKenttia}, helikopterikenttiä"
      f" on {helikopteriKenttia} ja suljettuja kenttiä {suljettujaKenttia}.")
