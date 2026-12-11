import queue

binarna_liczba = queue.LifoQueue()
liczba_dziesietna = int(input("Podaj liczbę: "))

while liczba_dziesietna > 0:
    binarna_cyfra = liczba_dziesietna % 2
    binarna_liczba.put(binarna_cyfra)
    nastepna = liczba_dziesietna // 2
    liczba_dziesietna = nastepna

while not binarna_liczba.empty():
    cyfra = binarna_liczba.get()
    print(cyfra,end="")