
from geopy.distance import distance
import mysql.connector
yhteys = mysql.connector.connect(
         host="127.0.0.1",
         port= 3306,
         database="flight_game",
         user="root",
         password="root1234",
         autocommit=True
         )
#palauttaa lat,lon
def haeSijainti(icaoKoodi):
    lat, lon =(0,0)
    sql = "select ident, latitude_deg, longitude_deg from airport where ident ='"+icaoKoodi+"'"
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    if (kursori.rowcount>0):
        for rivi in tulos:
            lat=rivi[1]
            lon=rivi[2]
    return lat, lon

def laskeValimatka(icaoEka, icaoToka):
    latitudeOne = haeSijainti(icaoEka)[0]
    longitudeOne = haeSijainti(icaoEka)[1]
    latitudeTwo = haeSijainti(icaoToka)[0]
    longitudeTwo = haeSijainti(icaoToka)[1]
    a = latitudeOne, longitudeOne
    b = latitudeTwo, longitudeTwo
    print(distance(a, b))

icaoEka = input("Syötä ensimmäinen ICAO koodi: ")
icaoToka = input("Syötä toinen ICAO koodi: ")
laskeValimatka(icaoEka, icaoToka)



#haeSijainti("EFHK")
#print(haeSijainti("EFHK")[0])
#print(haeSijainti("EFHK")[1])