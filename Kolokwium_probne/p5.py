def f(binary_number):
    wartosc = True
    for znak in binary_number:
        if znak != "1" and znak != "0":
            wartosc = False
    return wartosc


#if __name__ == "__main__":
#    print(f("101101"))
#    print(f("1311a10100"))