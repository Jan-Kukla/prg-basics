import json
# Read the contents of the json file
with open("voting.json", encoding="utf-8") as plik:
    dane = json.load(plik)

# Vote for a person
print(dane)
person_name = input('Name of the person you are voting for: ')

# Save voting data to json file
with open("voting.json", "w", encoding="utf-8") as docelowy:
    if person_name in dane:
        dane[person_name] += 1
    else:
        dane[person_name] = 1
    json.dump(dane, docelowy, ensure_ascii=False)