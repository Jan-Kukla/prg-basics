def f(size1,size2):
    rozmiar1 = 0
    rozmiar2 = 0
    if size1 == "M":
        rozmiar1 = 2
    elif size1 == "L":
        rozmiar1 = 3
    elif size1 == "S":
        rozmiar1 = 1

    if size2 == "M":
            rozmiar2 = 2
    elif size2 == "L":
        rozmiar2 = 3
    elif size2 == "S":
        rozmiar2 = 1

    if rozmiar1 < rozmiar2:
        return 2
    elif rozmiar1 > rozmiar2:
        return 1
    else:
        return 0

#if __name__ == "__main__":
#    print(f("L","S"))
#    print(f("M","L"))
#    print(f("S","S"))