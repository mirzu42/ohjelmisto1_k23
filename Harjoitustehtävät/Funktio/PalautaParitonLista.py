#Kirjoita funktio, joka saa parametrinaan listan kokonaislukuja. Ohjelma palauttaa toisen listan, joka on muuten samanlainen
# kuin parametrina saatu lista paitsi että siitä on karsittu pois kaikki parittomat luvut. Kirjoita testausta varten pääohjelma,
# jossa luot listan, kutsut funktiota ja tulostat sen jälkeen sekä alkuperäisen että karsitun listan.

lukuja = [4,3,5,2,6,7,34,56,78,43,11,12]

def palauta_pariton_lista(lista):
    paritonlista=[]
    for i in lista:
        if(i%2!=0):
            paritonlista.append(i)
        else:
            continue
    return paritonlista
print("Parittomat luvut lista: ")
for x in palauta_pariton_lista(lukuja):
    print(x)

print("Alkuperäiset luvut lista: ")
for z in lukuja:
    print(z)