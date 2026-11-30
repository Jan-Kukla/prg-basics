tablica = [[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
for y in range(len(tablica)):
    for x in range(len(tablica)):
        tablica[y][x] = (y + 1) * (x + 1)
print(tablica)