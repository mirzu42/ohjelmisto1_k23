import mysql.connector
yhteys = mysql.connector.connect(
         host="127.0.0.1",
         port= 3306,
         database="flight_game",
         user="root",
         password="root1234",
         autocommit=True
         )

def haeKoodilla(icaoKoodi):
    sql="SELECT ident, name FROM airport WHERE ident='"+icaoKoodi+"'"
    #print(sql)
    kursori = yhteys.cursor()
    kursori.execute(sql)
    tulos = kursori.fetchall()
    if kursori.rowcount >0:
        for rivi in tulos:
            print(f"{icaoKoodi} on {rivi[1]}")

icao = input("Syötä ICAO koodi: ")
haeKoodilla(icao)