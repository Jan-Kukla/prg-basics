translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}
slowo_angielskie = input("Podaj słowo angielskie: ")
if slowo_angielskie in translations:
    print(translations[slowo_angielskie])
else:
    print("Nie mamy tego w słowniku.")