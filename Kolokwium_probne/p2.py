def f(n1,n2,n3):
    wartosc = True
    if n1 == n2 or n1 == n3 or n2 == n3:
        wartosc = False
    return wartosc


#if __name__ == "__main__":
#    print(f(2,9,2))