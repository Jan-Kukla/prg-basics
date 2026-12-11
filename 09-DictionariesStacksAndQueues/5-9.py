import csv
with open("vehicle.txt") as baza:
    zawartosc = baza.read()
tablica_zawartosci = zawartosc.splitlines()
wojewodztwa = {}
for linia in tablica_zawartosci:
    znak_wojewodztwa = linia[0:1]
    if znak_wojewodztwa in wojewodztwa:
        wojewodztwa[znak_wojewodztwa] += 1
    else:
        wojewodztwa[znak_wojewodztwa] = 0

with open('province.csv', newline='',encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for wiersz in reader:
        print(wiersz['Name']," - ",wojewodztwa[wiersz['Letter']])