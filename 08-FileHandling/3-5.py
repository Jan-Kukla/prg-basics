###
# Checks the correctness of username and password
#
import re

# read username and password from keyboard
username = input("Podaj nazwe uzytkownika: ")
password = input("Podaj haslo: ")

# pattern (criteria) for username and password
username_pattern = '^[a-z]{5}[a-z]+$'
password_pattern = '^[\\w_]{7}[\\w_]+$'

# check if username and password are ok
username_match = re.match(username_pattern,username)
password_match = re.match(password_pattern,password)

# print results
if username_match and password_match:
   print("Wszystko jest dobrze.")
else:
   print("Nazwa uzytkownika lub haslo jest niepoprawne.") 