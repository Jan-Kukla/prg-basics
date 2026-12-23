import contact
class contact_list:
    def __init__(self):
        self.lista = []

    def dodac(self,imie,nazwisko,adres,nr_tel):
        kontakt = contact.contact(imie,nazwisko,adres,nr_tel)
        self.lista.append(kontakt)

    def wyswietl(self):
        for element in self.lista:
            print(element.wyswietl())