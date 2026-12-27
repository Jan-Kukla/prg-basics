stock = [(20,5.50),(15,8.30),(37,3.85),(4,11.60)]
suma = sum(list(map(lambda lista: lista[0] * lista[1],stock)))
print(suma)