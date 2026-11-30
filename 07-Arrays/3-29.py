def create_2d_arr(x,y):
    tablica = []
    for a in range(y):
        tabela = []
        for b in range(x):
            tabela.append(0)
        tablica.append(tabela)
    return tablica

print(create_2d_arr(5,3))