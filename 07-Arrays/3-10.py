arr1 = [4,36,12,28,9,44,5]
arr2 = [5,1,36]
nowa = []
for el in arr1:
    czy = True
    for em in arr2:
        if el == em:
            czy = False
    if czy:
        nowa.append(el)
print(nowa)