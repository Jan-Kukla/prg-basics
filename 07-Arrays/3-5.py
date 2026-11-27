arr = [15, 8, 31, 47, 2, 19]
suma = 0
ile = 0
for i in range(len(arr)):
    print(arr[i])
    suma += arr[i]
    ile += 1
srednia = suma / ile
print("Średnia: ",srednia)