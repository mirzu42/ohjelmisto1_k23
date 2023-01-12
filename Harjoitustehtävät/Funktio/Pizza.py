import math
EkaPizzaHalkaisija = float(input("Syötä ensimmäisen pizzan halkaisija sentteinä: "))
EkaPizzaHinta = float(input("Syötä ensimmäisen pizzan hinta euroina: "))
TokaPizzaHalkaisija = float(input("Syötä toisen pizzan halkaisija sentteinä: "))
TokaPizzaHinta = float(input("Syötä toisen pizzan hinta euroina: "))
def pizza_hinta_laatu(halkaisija, hinta):
    piiri = halkaisija/2
    pinta_ala_cm = math.pi*piiri**2
    pinta_ala_m = pinta_ala_cm/10000
    print("pinta ala on " + str(pinta_ala_m))
    hintaPerNeliöMetri = hinta/pinta_ala_m
    print("Hinta per neliömetri on: " + str(round(hintaPerNeliöMetri, 2)) +"€")
    return hintaPerNeliöMetri

EkaPizzaHintaPerNelioMetri = pizza_hinta_laatu(EkaPizzaHalkaisija, EkaPizzaHinta)
TokaPizzaHintaPerNelioMetri = pizza_hinta_laatu(TokaPizzaHalkaisija, TokaPizzaHinta)

if (EkaPizzaHintaPerNelioMetri>TokaPizzaHintaPerNelioMetri):
    print("Toinen pizza on halvempi!")
elif (EkaPizzaHintaPerNelioMetri==TokaPizzaHintaPerNelioMetri):
    print("Pizzat ovat samanhintaisia.")
else:
    print("Ensimmäinen pizza on halvempi!")





