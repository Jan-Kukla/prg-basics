def f(amount_to_pay):
    kwota = amount_to_pay
    liczba_monet = 0
    ile_piatek = kwota // 5
    kwota = kwota % 5
    ile_dwojek = kwota // 2
    kwota = kwota % 2
    ile_jedynek = kwota
    liczba_monet = ile_piatek + ile_dwojek + ile_jedynek
    return liczba_monet
    

#if __name__ == "__main__":
#    print(f(31))