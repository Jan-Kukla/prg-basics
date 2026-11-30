arr = [7,9,2,4,5,6]
parzyste = []
nieparzyste = []
for el in arr:
    if el % 2 == 1:
        nieparzyste.append(el)
    else:
        parzyste.append(el)
for i in range(len(nieparzyste)):
    parzyste.append(nieparzyste[i])
print(parzyste)