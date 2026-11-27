def f(sentence):
    suma = 0
    for znak in sentence:
        suma += ord(znak)
    if suma % 3 == 0:
        return True
    else:
        return False


#if __name__ == "__main__":
#    print(f("hello word"))
#    print(f("university"))
#    print(f("student"))