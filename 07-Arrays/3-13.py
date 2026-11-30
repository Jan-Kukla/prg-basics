arr = [15, 38, 7, 23, 14]
def occurs(number, array):
    czy = False
    for el in array:
        if el == number:
            czy = True
    if czy == False:
        return f"Result: number {number} doesn't appear in the array"
    else:
        return f"Result: number {number} appears in the array"
numer = int(input("Podaj numer: "))
print(f'Array: {arr}')
print(occurs(numer,arr))