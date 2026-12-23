import ebook

ebook1 = ebook.Ebook("Ksiaze","Machiavelli",120)
ebook1.otworz()
#print(ebook1.tytul," ",ebook1.autor," ",ebook1.ile_stron)
print(ebook1.status())
ebook1.nastepna_strona()
ebook1.nastepna_strona()
ebook1.nastepna_strona()
ebook1.nastepna_strona()
print(ebook1.status())
ebook1.zamknij()
ebook1.nastepna_strona()
ebook1.nastepna_strona()