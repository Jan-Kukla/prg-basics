paragraph = "cat dog mouse cat rat cat mouse"
lista = paragraph.split()
slownik = {}
for slowo in lista:
    if slowo in slownik:
        slownik[slowo] += 1
    else:
        slownik[slowo] = 1
print(slownik)