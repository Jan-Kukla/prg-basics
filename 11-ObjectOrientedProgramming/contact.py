class contact:
    def __init__(self,imie,nazwisko,adres,nr_tel):
        self.imie = imie
        self.nazwisko = nazwisko
        self.adres = adres
        self.nr_tel = nr_tel

    def wyswietl(self):
        return(f'Imię: {self.imie} Nazwisko: {self.nazwisko} Adres: {self.adres} Numer telefonu: {self.nr_tel}')