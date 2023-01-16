#Tehtävä1 ja 2
class Hissi():
    nykyinenKerros = 0

    def __init__(self, alin, ylin):
        self.alin = alin
        self.ylin = ylin
        self.nykyinenKerros=alin



    def siirry_kerrokseen(self, kerros):
        if(self.nykyinenKerros<self.ylin and (kerros<=self.ylin)):
            for i in range (kerros - self.nykyinenKerros):
                self.kerros_ylos()
        if (self.nykyinenKerros>self.alin and kerros>=self.alin):
            for x in range(self.nykyinenKerros - kerros):
                self.kerros_alas()
        return
    def kerros_ylos(self):
        if (self.nykyinenKerros<self.ylin):
            self.nykyinenKerros+=1
            print(f"Hissi on nyt kerroksessa {self.nykyinenKerros}")
        return
    def kerros_alas(self):
        if (self.nykyinenKerros>self.alin):
            self.nykyinenKerros-=1
            print(f"Hissi on nyt kerroksessa {self.nykyinenKerros}")
        return

hissi = Hissi(1, 10)

hissi.siirry_kerrokseen(10)
hissi.siirry_kerrokseen(122)
hissi.siirry_kerrokseen(3)
hissi.siirry_kerrokseen(1)
