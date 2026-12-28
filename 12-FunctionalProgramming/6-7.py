zawodnicy = [(17,15,16,17,15),
 (16,18,19,17,19),
 (19,15,15,19,18),
 (18,17,19,15,16)]

oceny = list(map(lambda oceny: sum(oceny) - min(oceny) - max(oceny),zawodnicy))
print(oceny)