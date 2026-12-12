import queue
def f(expression):
    tablica = expression.split()
    stos = queue.LifoQueue()

    #for znak in expression:
    #    if znak != " ":
    #        tablica.append(znak)
    #print(tablica)
    for a in range(len(tablica)):
        if tablica[a] in "+-":
            drugi = stos.get()
            pierwszy = stos.get()
            if tablica[a] == "+":
                nastepny = int(pierwszy) + int(drugi)
            else:
                nastepny = int(pierwszy) - int(drugi)
            stos.put(nastepny)
        else:
            stos.put(tablica[a])
    ostateczny = stos.get()
    return ostateczny

if __name__ == "__main__":
    print(f("2 3 +"))
    print(f("2 6 + 4 5 - +"))
    print(f("11 7 + 15 - 14 +"))