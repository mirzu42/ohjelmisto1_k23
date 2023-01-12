import math
print ("Syötä leivisköjen lukumäärä: ")
leiviskaLukumaara = float(input())
print ("Syötä naulojen lukumäärä: ")
naulaLukumaara = float(input())
print ("Syötä luotien lukumäärä: ")
luotiLukumaara = float(input())


luotiPaino = 13.3
naulaPaino = 32*luotiPaino
leiviskaPaino = 20*naulaPaino

kokonaispaino = luotiPaino*luotiLukumaara + naulaPaino*naulaLukumaara + leiviskaPaino*leiviskaLukumaara

kilogrammat = kokonaispaino/1000
grammat = kokonaispaino - math.floor(kilogrammat)*1000

print("Massa nykymittojen mukaan: ")
print (str(math.floor(kilogrammat)) + " kilogrammaa ja " + str((round(grammat, 2))) + " grammaa.")
