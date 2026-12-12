import json
def  f(years, course, average_grade):
    liczba_studentow = 0
    with open("data.json",encoding="utf-8") as plik:
        dane = json.load(plik)
    for student in dane:
        srednia = 0
        suma = 0
        ilosc = 0
        for ocena in student["studies"]["courses"]:
            if ocena["name"] == course:
                suma = sum(ocena["grades"])
                ilosc += len(ocena["grades"])
        if ilosc != 0:
            srednia = suma / ilosc
        if student["age"] >= years and srednia >= average_grade:
            liczba_studentow += 1
            #print(srednia)
    return liczba_studentow

if __name__ == "__main__":
    print(f(25, "statistics", 4))