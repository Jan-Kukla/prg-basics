import json

with open("euro.json", "r", encoding="utf-8") as plik:
    dane = json.load(plik)

lista = dane["rates"]
print("Date\tBuying Rate\tSelling Rate")
print("===================================")
for kurs in lista:
    print(f'{kurs["effectiveDate"]}\t{kurs["bid"]}\t{kurs["ask"]}')