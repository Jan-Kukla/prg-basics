class C:
    def __init__(self,slownik):
        self.stadion = slownik

    def m1(self,s,n):
        self.stadion[s] = n
        
    def m2(self,s):
        ile = 0
        for znak in s:
            #print(znak)
            if znak in self.stadion.keys():
                ile += self.stadion[znak]
        return ile
    
    #def sprawdz(self,s):
    #    ile = 0
    #    for znak in s:
    #        #print(self.stadion[znak])
    #        ile += self.stadion[znak]
    #    print(ile)


stadion1 = C({"A":120,"D":150,"G":90,"K":110})
stadion1.m1("G",130)
print(stadion1.m2("GD"))
print(stadion1.m2("KEJ"))
#stadion1.sprawdz("AD")