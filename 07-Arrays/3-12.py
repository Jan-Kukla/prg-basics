arr = [2,3,2,5,8,1,9,8]
unikalne = []
for a in arr:
    licznik = 0
    for b in arr:
        if a == b:
            licznik += 1
    if licznik < 2:
        unikalne.append(a)
print(f'Array: {arr}')
print(f'Unique elements: {unikalne}')