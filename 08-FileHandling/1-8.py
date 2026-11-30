def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

plik = read_from_file('pets.txt')
podzial = plik.splitlines()

suma = 0
for linia in podzial:
    tablica = linia.split()
    ile = len(tablica)
    suma += ile

print(suma)