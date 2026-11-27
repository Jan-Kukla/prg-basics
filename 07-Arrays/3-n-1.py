tablica = [34,7,19,4,21,8]
licznik = 0
calosc = 0
while licznik < len(tablica):
    if tablica[licznik] % 2 == 0:
        calosc += tablica[licznik]
    licznik += 1
print(calosc)