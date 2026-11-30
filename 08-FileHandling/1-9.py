###
# Prints employees employed in a specified position.
#

# Employee List
file_name = 'it_company.csv'

# Position
job_title = 'Software Engineer'

index = 1
with open(file_name) as plik:
    for line in plik:
        if job_title in line:
            print(f'{index}.{line}')
            index += 1