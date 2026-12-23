class Ebook:
    def __init__(self,tytul,autor,ile_stron):
        self.tytul = tytul
        self.autor = autor
        self.ile_stron = ile_stron
        self.ktora_strona = 1
        self.otwarta = False

    def otworz(self):
        self.otwarta = True

    def zamknij(self):
        self.otwarta = False

    def nastepna_strona(self):
        if self.otwarta:
            if self.ktora_strona < self.ile_stron:
                self.ktora_strona += 1
        else:
            print("Ksiazka zamknieta.")

    def poprzednia_strona(self):
        if self.otwarta:
            if self.ktora_strona > 1:
                self.ktora_strona -= 1
        else:
            print("Ksiazka zamknieta.")

    def status(self):
        if self.otwarta:
            return f'{self.tytul} {self.autor} {self.ile_stron} otwarta na {self.ktora_strona}'
        else:
            return f'{self.tytul} {self.autor} {self.ile_stron} zamknieta'