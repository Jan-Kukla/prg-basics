import emails
with open("email.txt","r",encoding="utf-8") as plik:
    tresc = plik.read()

nadawca = emails.email_sender(tresc)
odbiorca = emails.email_recipient(tresc)
temat = emails.email_subject(tresc)
tresci = emails.email_body(tresc)
print(f'Nadawca: {nadawca[0]}')
print(f'Odbiorca: {odbiorca[0]}')
print(f'Temat: {temat[0]}')
print("Treść:")
for linia in tresci:
    print(linia)
