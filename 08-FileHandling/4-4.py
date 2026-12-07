with open("it_company.csv") as plik:
    zawartosc = plik.read()
    tab_zawartosci = zawartosc.splitlines()

ktora = 0
czy = 1

while czy == 1:
    try:
        start = ktora
        koniec = ktora + 5
        for x in range(start,koniec):
            ktora += 1
            print(tab_zawartosci[x])
        input("Press Enter key...")
    except IndexError:
        czy = 0