import queue
def f(rpn_expression):
    stos = queue.LifoQueue()
    wyrazenie = rpn_expression.split() #
    for znak in wyrazenie: #
        if znak in "+*":
            pierwszy = stos.get()
            drugi = stos.get()
            if znak == "+":
                stos.put(pierwszy + drugi)
            else:
                stos.put(pierwszy * drugi)
        elif znak != " ":
            znak = int(znak)
            stos.put(znak)
    wynik = stos.get()
    return wynik

if __name__ == "__main__":
    #print(f("2 3 + 4 *"))
    #print(f("1 2 + 3 4 + *"))
    #print(f("5"))
    print(f("0 0 +"))
    print(f("0 10 *"))
    print(f("10 20 + 30 +"))
    print(f("7 8 * 2 +"))