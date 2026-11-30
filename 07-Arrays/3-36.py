def splaszczenie(tablica):
    nowa = []
    for w in tablica:
        for k in w:
            nowa.append(k)
    return nowa

print(splaszczenie([[2, 3],[1, 5]]))
print(splaszczenie([[5, 0, 3, 7, 5],[9, 0, 9, 1, 2]]))
print(splaszczenie([[2, 1],[3, 5],[7, 4],[2, 6]]))