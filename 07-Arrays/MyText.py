def ileslow(text):
    ile = 1
    for znak in text:
        if znak == " ":
            ile += 1
    return ile

def alfabet(text):
    tablica = []
    slowo = ""
    for znak in text:
        if znak == " ":
            tablica.append(slowo)
            slowo = ""
        else:
            slowo += znak
    tablica.append(slowo)
    slowo = ""
    tablica = sorted(tablica)
    return tablica

def dlugosc(text):
    tablica = []
    slowo = ""
    for znak in text:
        if znak == " ":
            tablica.append(slowo)
            slowo = ""
        else:
            slowo += znak
    tablica.append(slowo)
    slowo = ""
    tablica = sorted(tablica, key=len,reverse=True)
    return tablica