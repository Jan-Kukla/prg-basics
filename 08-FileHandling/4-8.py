import re
with open('files.txt') as plik:
    zawartosc = plik.read()
lista = re.findall(".+\.[a-z]{4}",zawartosc)
print(lista)