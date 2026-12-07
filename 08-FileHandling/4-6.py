plik = input("Podaj tytuł pliku textowego: ")
try:
    with open(plik) as file:
        przeczytany = file.read()
    linie = przeczytany.splitlines()
    ile_wierszy = len(linie)
    ile_slow = 0
    ile_znakow = 0
    slowa = []
    for linia in linie:
        ile_znakow += len(linia)
        tymczasowa_linia = linia.split()
        ile_slow += len(tymczasowa_linia)
    print(f'{ile_wierszy} wierszy, {ile_slow} slow, {ile_znakow} znakow')

except FileNotFoundError:
    print("Pliku nie znaleziono")