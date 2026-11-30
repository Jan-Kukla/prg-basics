arr = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
dlugosc = 0
ktore = 0
print("Names:",end=" ")
for i in range(len(arr)):
    print(arr[i],end=" ")
    if dlugosc < len(arr[i]):
        dlugosc = len(arr[i])
        ktore = i
print()
print("Longest name: ",arr[ktore])