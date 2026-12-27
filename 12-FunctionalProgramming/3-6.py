lista = [3.0,5.0,2.0,3.5,4.0,4.0,3.5,2.0,4.0,2,0]
lista2 = list(filter(lambda x: x != 0 and x != 2,lista))
srednia = sum(lista2) / len(lista2)
print(srednia)