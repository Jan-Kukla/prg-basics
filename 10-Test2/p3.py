def f(array2D):
    wiersze = []
    kolumny = []
    parametr = len(array2D)
    for a in range(parametr):
        wiersze.append(0)
        kolumny.append(0)
    for y in range(parametr):
        wiersz = 0
        for x in range(parametr):
            wiersz += array2D[y][x]
            kolumny[x] += array2D[y][x]
        wiersze[y] = wiersz
    odp = True
    for b in range(parametr):
        if kolumny[b] != wiersze[b]:
            odp = False
    return odp

if __name__ == "__main__": 
    print(f([[3,7,2],[4,2,5],[5,2,1]]))
    print(f([[3,7,2],[4,2,5],[9,2,1]]))