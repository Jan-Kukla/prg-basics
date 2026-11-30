###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    numer = 1
    for line in file:
        print(f'{numer}.',line, end="")
        numer += 1