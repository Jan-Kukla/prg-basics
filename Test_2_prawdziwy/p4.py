def f(items):
    suma = 0
    for klucz in items:
        suma += items[klucz]
    return suma

if __name__ == "__main__":
    print(f({"apple":3, "banana":5, "orange":2}))
    print(f({"pen":4, "book":6}))
    print(f({}))