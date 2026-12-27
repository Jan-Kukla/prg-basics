name = "Jan"
surname = "Kukla"
initials = lambda n,s: f'{n[0]}{s[0]}'

wynik = initials(name,surname)
print(wynik)