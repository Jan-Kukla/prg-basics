def drugi_najwiekszy(tablica):
    najwiekszy = tablica[0]
    for j in tablica:
        if j > najwiekszy:
            najwiekszy = j
    drugi = tablica[0]
    for i in tablica:
        if i > drugi and i < najwiekszy:
            drugi = i
    return i

def roznica_naj(tablica):
    najmniejszy = tablica[0]
    najwiekszy = tablica[0]
    for i in tablica:
        if i > najwiekszy:
            najwiekszy = i
        if i < najmniejszy:
            najmniejszy = i
    roznica = najwiekszy - najmniejszy
    return roznica

def mediana(tablica):
    for i in range(len(tablica)):
        for j in range(len(tablica) - 1):
            if tablica[j] > tablica[j + 1]:
                pierwszy = tablica[j]
                drugi = tablica[j + 1]
                tablica[j] = drugi
                tablica[j + 1] = pierwszy

    srodek = 0
    if (len(tablica) % 2 == 1):
        srodek = tablica[len(tablica) // 2]
    else:
        srodek = (tablica[(len(tablica) / 2)] + tablica[(len(tablica) / 2) - 1]) / 2
    return srodek

def najmniej_i_najwiecej(tablica):
    najmniejsze = tablica[0]
    najwieksze = tablica[0]
    for i in range(len(tablica)):
        if tablica[i] < najmniejsze:
            najmniejsze = tablica[i]
        if tablica[i] > najwieksze:
            najwieksze = tablica[i]
    return [najmniejsze,najwieksze]

def minusowy(tablica):
    ciag = ""
    for czesc in tablica:
        if czesc == tablica[len(tablica) - 1]:
            ciag += f'{czesc}'
        else:
            ciag += f'{czesc}-'
    return ciag