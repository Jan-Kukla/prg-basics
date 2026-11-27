def f(n):
    wartosc = 0
    if n == 1:
        wartosc = 0
    elif n == 2:
        wartosc = 1
    else:
        wartosc = f(n - 1) + f(n - 2)
    return wartosc



#if __name__ == "__main__":
#    print(f(5))
#    print(f(9))