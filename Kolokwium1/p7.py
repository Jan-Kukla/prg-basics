def f(number):
    pierwsza_liczba = 0
    druga_liczba = 1

    if number == pierwsza_liczba or number == druga_liczba:
        return True
    else:
        wspolczynnik = 1
        odpowiedz = False
        while number > pierwsza_liczba and number > druga_liczba:
            if wspolczynnik == 1:
                pierwsza_liczba += druga_liczba
                wspolczynnik = 2
            else:
                druga_liczba += pierwsza_liczba
                wspolczynnik = 1
            if number == pierwsza_liczba or number == druga_liczba:
                odpowiedz = True
        return odpowiedz

#if __name__ == "__main__":
#    print(f(5))
#    print(f(4))
