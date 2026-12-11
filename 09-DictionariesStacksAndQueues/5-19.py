import json
def liczba_pokoi(lista):
    suma_pokoi = len(lista)
    return suma_pokoi

def oplacone_rezerwacje(lista):
    liczba_oplaconych_rezerwacji = 0
    for pokoj in lista:
        if pokoj["paid"]:
            liczba_oplaconych_rezerwacji += 1
    return liczba_oplaconych_rezerwacji

def nieoplacone_rezerwacje(lista):
    liczba_nieoplaconych_rezerwacji = 0
    for pokoj in lista:
        if not pokoj["paid"]:
            liczba_nieoplaconych_rezerwacji += 1
    return liczba_nieoplaconych_rezerwacji

def wartosc_zaplaconych(lista):
    wartosc_calkowita = 0
    for pokoj in lista:
        if pokoj["paid"]:
            wartosc_calkowita += pokoj["nights"] * pokoj["price_per_night"]
    return wartosc_calkowita

def wartosc_niezaplaconych(lista):
    wartosc_calkowita = 0
    for pokoj in lista:
        if not pokoj["paid"]:
            wartosc_calkowita += pokoj["nights"] * pokoj["price_per_night"]
    return wartosc_calkowita

with open("reservations.json",encoding="utf-8") as plik:
    dane = json.load(plik)
    lista = dane["reservations"]
    print(f'Liczba pokoi: {liczba_pokoi(lista)}')
    print(f'Liczba oplaconych rezerwacji: {oplacone_rezerwacje(lista)}')
    print(f'Liczba nieoplaconych rezerwacji: {nieoplacone_rezerwacje(lista)}')
    print(f'Wartosc oplaconych rezerwacji: {wartosc_zaplaconych(lista)}')
    print(f'Wartosc nieoplaconych rezerwacji: {wartosc_niezaplaconych(lista)}')