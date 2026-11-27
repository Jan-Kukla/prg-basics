arr = [15, 8, 31, 47, 2, 19]
suma = 0
ile = 0
licznik = 0
while licznik < len(arr):
    print(arr[licznik])
    ile += 1
    suma += arr[licznik]
    licznik += 1
srednia = suma / ile
print("Średnia: ",srednia)
