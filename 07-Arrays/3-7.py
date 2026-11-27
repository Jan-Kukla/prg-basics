arr = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
dlugosc = 0
ktore = 0
print("Names:",end=" ")
for i in range(len(arr)):
    print(arr[i],end=" ")
    if dlugosc < len(arr[i]):
        dlugosc = arr[i]
        ktore = i
print("Longest name: ",arr[ktore])

poprawic