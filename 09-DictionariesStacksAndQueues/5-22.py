import json
product = {}

# read product data from keyboard
nazwa = input("Podaj nazwę produktu: ")
cena = input("Podaj cenę produktu: ")
zaplacona = input("Czy za produkt zapłacono? (tak/nie) ")
if zaplacona == "tak":
    zaplacone = True
else:
    zaplacone = False

product["name"] = nazwa
product["price"] = cena
product["paid"] = zaplacone

# save product data to json file
with open("produkt.json", "w", encoding="utf-8") as plik:
    json.dump(product,plik,ensure_ascii=False)