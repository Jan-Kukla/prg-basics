import json
with open("dogs.json",encoding="utf-8") as plik:
    dane = json.load(plik)

for pies in dane:
    if pies["age"] < 5:
        for key,value in pies.items():
            print(f'{key}: {value}')
        print()