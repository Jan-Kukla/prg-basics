def f(student1,student2):
    srednia_studenta_1 = 0
    ilosc_ocen_studenta_1 = 0
    srednia_studenta_2 = 0
    ilosc_ocen_studenta_2 = 0

    for znak in student1:
        if znak != ",":
            srednia_studenta_1 += int(znak)
            ilosc_ocen_studenta_1 += 1
    srednia_studenta_1 = srednia_studenta_1 / ilosc_ocen_studenta_1

    for znak in student2:
        if znak != ",":
            srednia_studenta_2 += int(znak)
            ilosc_ocen_studenta_2 += 1
    srednia_studenta_2 = srednia_studenta_2 / ilosc_ocen_studenta_2

    if srednia_studenta_1 > srednia_studenta_2:
        return 1
    elif srednia_studenta_1 < srednia_studenta_2:
        return 2
    else:
        return 0

#if __name__ == "__main__":
#    print(f("3,4,5","4,3"))
#    print(f("3,4,5","5,5,4,5"))
#    print(f("3,4,5,4","4,4"))