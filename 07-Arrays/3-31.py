tablica = [[-38, 19], [5,40],[-7,11],[29,16]]
wierszMin = 0
kolumnaMin = 0
wierszMax = 0
kolumnaMax = 0
najmniejsza = tablica[0][0]
najwieksza = tablica[0][0]
for a in range(len(tablica)):
    for b in range(len(tablica[a])):
        if tablica[a][b] < najmniejsza:
            kolumnaMin = b
            wierszMin = a
            najmniejsza = tablica[a][b]
        if tablica[a][b] > najwieksza:
            kolumnaMax = b
            wierszMax = a
            najwieksza = tablica[a][b]
print(f'{najmniejsza} w {kolumnaMin} {wierszMin}')
print(f'{najwieksza} w {kolumnaMax} {wierszMax}')