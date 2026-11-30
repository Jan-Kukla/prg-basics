def identity_matrix(n):
    macierz = []
    for y in range(n):
        wiersz = []
        for x in range(n):
            if x == y:
                wiersz.append(1)
            else:
                wiersz.append(0)
        macierz.append(wiersz)
    return macierz

def wymiarowa(macierz):
    for y in macierz:
        for x in y:
            print(x,end=" ")
        print()

macierz1 = identity_matrix(3)
macierz2 = identity_matrix(5)
macierz3 = identity_matrix(8)
wymiarowa(macierz1)
wymiarowa(macierz2)
wymiarowa(macierz3)