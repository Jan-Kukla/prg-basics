def f(array2D):
    suma = 0
    rozmiar = len(array2D)
    for skladnik in range(rozmiar):
        suma += array2D[skladnik][skladnik]
    return suma

if __name__ == "__main__":
    print(f([[1,2,3],[4,5,6],[7,8,9]]))
    print(f([[10,-2],[3,4]]))
    print(f([[2,0,0,1],[1,5,2,0],[0,3,-1,4],[2,1,0,6]]))