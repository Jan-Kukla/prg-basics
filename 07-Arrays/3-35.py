def transpose_matrix(m):
    macierz = []
    wiersze = len(m)
    kolumny = len(m[0])
    for a in range(kolumny):
        wiersz = []
        for b in range(wiersze):
            wiersz.append(m[b][a])
        macierz.append(wiersz)
    return macierz

def wypisz(m):
    for y in m:
        for x in y:
            print(x,end=" ")
        print()
    print("-----------")

macierz1 = transpose_matrix([[1, 2, 3],[4, 5, 6],[7, 8, 9]])
macierz2 = transpose_matrix([[1, 2, 3, 4, 5],[6, 7, 8, 9, 0]])
macierz3 = transpose_matrix([[5, 6, 7, 8]])

wypisz(macierz1)
wypisz(macierz2)
wypisz(macierz3)
