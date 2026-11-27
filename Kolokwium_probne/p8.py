def f(palindron):
    slowo_od_tylu = ""
    for znak in palindron:
        slowo_od_tylu = znak + slowo_od_tylu
    if slowo_od_tylu == palindron:
        return True
    else:
        return False


#if __name__ == "__main__":
#    print(f("radar"))
#    print(f("12-11-21"))
#    print(f("book"))