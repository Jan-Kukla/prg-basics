kr = (10,20,30,40,50)
licznik = len(kr) - 1
print("Reverse order:",end=" ")
for i in range(len(kr)):
    print(kr[licznik - i],end=",")