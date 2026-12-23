class Statistics:
    def __init__(self,zbior):
        self.zbior = zbior

    def dodaj(self,liczba):
        self.zbior.append(liczba)

    def wyswietl(self):
        for liczba in self.zbior:
            print(liczba,end=" ")

    def max(self):
        print(f'Największa liczba: {max(self.zbior)}')

    def min(self):
        print(f'Najmniejsza liczba: {min(self.zbior)}')

    def srednia(self):
        print(f'Średnia: {sum(self.zbior) / len(self.zbior)}')

    def mediana(self):
        posortowane = sorted(self.zbior)
        print(posortowane)
        if len(posortowane) % 2 == 1:
            print(f'Mediana: {posortowane[len(posortowane)//2]}')
        else:
            odp = (posortowane[int(len(posortowane) / 2)] + posortowane[int(len(posortowane)/2) - 1]) / 2
            print(f'Mediana: {odp}')
