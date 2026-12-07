countries = [
{"name":"Poland", "population":38000000},
{"name":"France", "population":40000000},
{"name":"UK", "population":53000000},
{"name":"Germany", "population":26000000},
{"name":"Spain", "population":35000000}
]

for key in countries[0]:
    print(key.upper(),end=" ")
print()

for kraj in countries:
    print(f'{kraj['name']} {kraj['population']}')