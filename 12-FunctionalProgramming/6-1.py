tablica = []
for i in range(1,21):
    tablica.append(i)
#print(tablica)
potegi = list(map(lambda a: a ** 3,tablica))
print(potegi)