def  f(first_letter,last_letter):
    ilosc_takich_slow = 0
    with open("data.txt",encoding="utf-8") as plik:
        zawartosc = plik.read()
    slowa = zawartosc.split()
    for slowo in slowa:
        if slowo[0] == first_letter and slowo[-1] == last_letter:
            ilosc_takich_slow += 1
    return ilosc_takich_slow

if __name__ == "__main__":
    print(f("w","d"))