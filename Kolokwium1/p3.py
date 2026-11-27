def f(product_code):
    suma = int(product_code[0]) + int(product_code[1]) + int(product_code[2])
    reszta = suma % 7
    if reszta == int(product_code[3]):
        return True
    else:
        return False

#if __name__ == "__main__":
#    print(f("1082"))
#    print(f("2035"))
#    print(f("1114"))
#    print(f("7071"))
