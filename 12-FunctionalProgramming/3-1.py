eurowe_transakcje = [15.90,38.47,4.07,132.70,9.15]
zlotowe = list(map(lambda kwota: kwota * 4.5,eurowe_transakcje))
print(zlotowe)