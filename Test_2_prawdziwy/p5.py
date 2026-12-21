def f(text,letter):
    ile = 0
    for litera in text:
        if litera.lower() == letter.lower():
            ile += 1
    return ile

if __name__ == "__main__":
    print(f("You never get a second chance to make a first impression","e"))
    print(f("Programming in python","p"))
    print(f("Banana","a"))