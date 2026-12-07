import csv
with open('it_company.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        if(row['Job Title'] == "Graphic Designer"):
            print(row['First Name'],row['Last Name'],row['Email'])
