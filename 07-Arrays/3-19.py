arr = [1,2,3,4,5,6,7,8,9]
co = int(input("Podaj liczbę: "))
ile = 0
for liczba in arr:
    if liczba > co:
        ile += 1
print(ile)