import csv
def  f(value):
    ile_pracownikow = 0
    with open("data.csv",newline="") as plik:
        reader = csv.DictReader(plik)
        for pracownik in reader:
            #print(pracownik["salary"])
            #if pracownik["salary"] != None:
            if int(pracownik["salary"]) >= value:
                ile_pracownikow += 1
    return ile_pracownikow

if __name__ == "__main__":
    print(f(9200))
    print(f(11640))
    #print(f(17820))