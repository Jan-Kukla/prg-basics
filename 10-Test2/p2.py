def f(arr):
    slownik_liczb = {}
    for liczba in arr:
        if liczba in slownik_liczb:
            slownik_liczb[liczba] += 1
        else:
            slownik_liczb[liczba] = 1
    szukana = 0
    for key, value in slownik_liczb.items():
        if value == 1:
            szukana = key
    return szukana

if __name__ == "__main__": 
    print(f([7,7,7,7,7,5,7,7])) 