def f(sentence):
    ile_samoglosek = 0
    for litera in sentence:
        if litera == "a" or litera == "e" or litera == "i" or litera == "o" or litera == "u" or litera == "y":
            ile_samoglosek += 1
    return ile_samoglosek

#if __name__ == "__main__":
#    print(f("water"))
#    print(f("hello word"))