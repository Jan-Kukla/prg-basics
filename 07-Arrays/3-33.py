tablica = tablica = [
    [7, 3, 7, 9, 0],
    [2, 9, 0, 1, 5],
    [3, 8, 6, 4, 7]
]
for y in tablica:
    for x in y:
        print(x,end=" ")
    print()
for a in range(len(tablica)):
    pierwszy = tablica[a][0]
    ostatni = tablica[a][-1]
    tablica[a][0] = ostatni
    tablica[a][-1] = pierwszy
print("--------------")
for y in tablica:
    for x in y:
        print(x,end=" ")
    print()