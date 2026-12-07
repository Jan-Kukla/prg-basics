with open("plik4-11.txt","w") as plik:
    for x in range(1,101):
        pierwsza = x
        druga = x ** 2
        trzecia = x ** 3
        plik.write(f'{pierwsza} {druga} {trzecia}\n')
