def f(name):
    akronim = name[0]
    for ktory_znak in range(len(name)):
        if name[ktory_znak] == " ":
            akronim = akronim + name[ktory_znak + 1]
    return akronim
    #name.find(" ")

#if __name__ == "__main__":
#    print(f("Internet of Things"))
#    print(f("For Your Information"))
#    print(f("Python"))