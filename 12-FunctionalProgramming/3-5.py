radar = [48,47,54,50,42,68,39,46]
przekroczenia = list(filter(lambda predkosc:predkosc > 50,radar))
print(przekroczenia)