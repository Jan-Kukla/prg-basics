import queue
stos = queue.LifoQueue()
ciag_znakow = input("Podaj ciąg znaków: ")
for x in range(len(ciag_znakow)):
    stos.put(ciag_znakow[x])

ciag_do_wypisania = ""
while not stos.empty():
    znak = stos.get()
    ciag_do_wypisania += znak

print(ciag_do_wypisania)