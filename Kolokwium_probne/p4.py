def f(card_number):
    numer_karty = card_number
    zamaskowany_numer_karty = numer_karty[:2] + "**********" + numer_karty[-4:]
    return zamaskowany_numer_karty


#if __name__ == "__main__":
#    print(f("5290312400019022"))