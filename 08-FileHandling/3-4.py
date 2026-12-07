###
# Calculates the total value of money spent
#
import re # module for regular expressions

# file name with shopping report
email_file = 'report.txt'

# read the content of email
with open(email_file,"r",encoding="utf-8") as email:
   content = email.read()
email = content

# regular expression pattern
# for amounts
pattern = '€([0-9]+)'

# extract numbers from email
# tip: findall() method returns an array
amounts = re.findall(pattern, email)

# calculate the total purchases
suma = 0
for amount in amounts:
   suma += int(amount)

# print result
print(suma)