###
# Saves to a file a list of employees working at a specified position.
#

# file names
employees_file = 'it_company.csv'
position_file = 'software_engineer.txt'

# Position
job_title = 'Software Engineer'

# write selected employees to a file
with open(employees_file) as plik_z:
   with open(position_file,'w') as plik_do:
      for line in plik_z:
         if job_title in line:
            plik_do.write(line)