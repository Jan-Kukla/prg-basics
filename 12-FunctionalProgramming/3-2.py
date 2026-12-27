text = "I completely agree with you"
lista_slow = text.split()
#print(lista_slow)
lista_liczb = list(map(lambda slowo: len(slowo),lista_slow))
print(lista_liczb)