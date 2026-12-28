tablica = []
for i in range(1,21):
    tablica.append(i)

wybrane = list(filter(lambda a: a % 3 == 0 and a % 2 == 0,tablica))
print(wybrane)