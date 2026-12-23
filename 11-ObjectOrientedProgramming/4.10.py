class C:
    def __init__(self,lista):
        self.lista = lista

    def m(self,liczba):
        ile = 0
        for wpolrzedna in self.lista:
            if wpolrzedna[0] > 0 and wpolrzedna[1] > 0:
                ile += 1

        if ile >= liczba:
            return True
        else:
            return False

obiekt = C([[2,3],[1,8],[-6,4],[3,-7]])
print(obiekt.m(2))
print(obiekt.m(3))