def  f(array):
    najmniejsza = 0
    tablica_pomocnicza = []
    for wiersz in array:
        najmniejsza_lokalnie = min(wiersz)
        tablica_pomocnicza.append(najmniejsza_lokalnie)
    najmniejsza = min(tablica_pomocnicza)
    do_zwrotu = False
    for y in range(len(array)):
        for x in range(len(array[y])):
            if x == y and array[y][x] == najmniejsza:
                do_zwrotu = True
    return do_zwrotu

if __name__ == "__main__":
    print(f([[7,8],[5,3],[9,4]]))
    print(f([[7,8,5,3],[9,4,2,6]]))
    print(f([[2,4],[5,2]]))