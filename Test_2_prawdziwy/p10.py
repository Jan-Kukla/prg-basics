def f(arr):
    slownik = {}
    suma = 0
    for liczba in arr:
        if liczba in slownik:
            slownik[liczba] += 1
        else:
            slownik[liczba] = 1
    for klucz,wartosc in slownik.items():
        if wartosc > 1:
            suma += klucz
    return suma

if __name__ == "__main__":
    print(f([2,3,2,5,8,1,9,8]))
    print(f([4,4,4,1,2]))
    print(f([1,2,3]))