def f(number, even):
    suma = 0
    liczba = str(number)
    for cyfra in liczba:
        if (int(cyfra) % 2 == 0 and even) or int(cyfra) % 2 == 1 and not even:
            suma += int(cyfra)
    return suma


#if __name__ == "__main__":
#    print(f(3124,True))
#    print(f(3124,False))
#    print(f(20576,False))
#    print(f(20576,True))
#    print(f(13115,True))

