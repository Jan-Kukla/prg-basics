def f(player1,player2):
    gracz_1 = []
    gracz_2 = []
    for a in range(len(player1)):
        if player1[a] in "TJQKA":
            gracz_1.append(10)
        else:
            gracz_1.append(int(player1[a]))
    for b in range(len(player2)):
        if player2[b] in "TJQKA":
            gracz_2.append(10)
        else:
            gracz_2.append(int(player2[b]))
    wartosc_gracza_1 = sum(gracz_1)
    wartosc_gracza_2 = sum(gracz_2)
    if wartosc_gracza_1 >= wartosc_gracza_2:
        return True
    else:
        return False

if __name__ == "__main__":
    print(f("AJ972","AQT72"))
    print(f("9532","K8"))