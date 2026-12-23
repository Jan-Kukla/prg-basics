class C:
    def __init__(self,imie,nazwisko,wiek,staz):
        self.imie = imie
        self.nazwisko = nazwisko
        self.wiek = wiek
        self.staz = staz

    def __str__(self):
        zdanie = f'{self.imie}{self.nazwisko[0]}{self.staz}'
        if self.wiek >= 18:
            return(zdanie.upper())
        else:
            return(zdanie.lower())

pracownik1 = C("Anna","May",17,7)
pracownik2 = C("George","Brown",21,4)
print(pracownik1)
print(pracownik2)