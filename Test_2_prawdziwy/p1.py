def f(n):
    do_zwrotu = False
    if n % 2 == 0 and n >= 0:
        do_zwrotu = True
    return do_zwrotu

if __name__ == "__main__":
    print(f(4))
    print(f(7))
    print(f(-2))