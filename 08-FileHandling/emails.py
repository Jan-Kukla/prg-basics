import re

def email_sender(plik):
    adres = re.findall('From:.*<(.*)>',plik)
    return adres


def email_recipient(plik):
    adres = re.findall('To:.*<(.*)>',plik)
    return adres

def email_subject(plik):
    adres = re.findall('Subject: (.*)',plik)
    return adres

def email_body(plik):
    linie = plik.splitlines()
    czy_dodac = False
    do_wyslania = []
    for linia in linie:
        if czy_dodac:
            do_wyslania.append(linia)
        else:
            czy_zmienic = re.match('Hi Anna,',linia)
            if czy_zmienic:
                czy_dodac = True
                do_wyslania.append(linia)
    return do_wyslania
