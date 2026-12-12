def f(subjects):
    slownik = subjects
    for key,value in slownik.items():
        slownik[key] = sum(value) / len(value)
    najwieksze = max(slownik.values())
    przedmiot = ""
    for key,value in slownik.items():
        if value == najwieksze:
            przedmiot = key
    return przedmiot

if __name__ == "__main__":
    print(f({"math": [4, 5, 3, 10],"comp": [5, 5, 6],"physics": [3, 4, 4]}))