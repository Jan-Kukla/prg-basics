import queue
dzialanie = queue.LifoQueue()
czy_dalej = True
while czy_dalej:
    uzytkownik = input("Wpisz coś: ")
    if uzytkownik == "=":
        czy_dalej = False
    elif uzytkownik in "+-*/":
        pierwsza_liczba = dzialanie.get()
        druga_liczba = dzialanie.get()
        if uzytkownik == "+":
            do_dodania = pierwsza_liczba + druga_liczba
        elif uzytkownik == "-":
            do_dodania = pierwsza_liczba - druga_liczba
        elif uzytkownik == "*":
            do_dodania = pierwsza_liczba * druga_liczba
        elif uzytkownik == "/":
            do_dodania = pierwsza_liczba / druga_liczba   
        dzialanie.put(do_dodania)         
    else:
        uzytkownik = int(uzytkownik)
        dzialanie.put(uzytkownik)
wynik = dzialanie.get()
print(wynik)