tab = [("Smith","Lucy"),("Jones","Janet"),("Lee","Jerry"),
   ("Jackson","Peter"),("Johnson","Rick"),
   ("Lewis","Terry"),("Clarke","Robin")]

zmienione = list(map(lambda dane: dane[0].upper() + ", " + dane[1],tab))
print(zmienione)