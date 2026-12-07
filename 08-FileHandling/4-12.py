import csv

def dopasowanie(gatunek,tytul):
    if gatunek == "Fantasy":
        with open("books_fantasy.txt", "a") as plik5:
            plik5.write(f'{tytul}\n')
    elif gatunek == "Historical":
        with open("books_historical.txt", "a") as plik6:
            plik6.write(f'{tytul}\n')
    elif gatunek == "Romance":
        with open("books_romance.txt", "a") as plik7:
            plik7.write(f'{tytul}\n')
    if gatunek == "Classic":
        with open("books_classic.txt", "a") as plik8:
            plik8.write(f'{tytul}\n')

with open("books_fantasy.txt", "w") as plik1:
    plik1.write("")

with open("books_historical.txt", "w") as plik2:
    plik2.write("")

with open("books_romance.txt", "w") as plik3:
    plik3.write("")

with open("books_classic.txt", "w") as plik4:
    plik4.write("")


with open('books.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        dopasowanie(row['Genre'],row['Title'])