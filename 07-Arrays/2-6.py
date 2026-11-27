matrix = [
   [0,0,0],
   [0,0,0],
   [0,0,0]
]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if i == j:
            matrix[i][j] = 1

for a in range(len(matrix)):
    for b in range(len(matrix[a])):
        print(matrix[a][b],end=" ")
    print()