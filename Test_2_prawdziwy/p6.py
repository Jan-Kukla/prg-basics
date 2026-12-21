def f(set1,set2):
    zbior = set1 & set2
    zbior_posortowany = sorted(zbior)
    lista = []
    for element in zbior_posortowany:
        lista.append(element)
    return lista

if __name__ == "__main__":
    print(f({"python", "coding", "music"},{"coding", "games", "python"}))
    print(f(set("abcde"), set("cdefg")))
    print(f({"a", "b"}, {"c", "d"}))
    print(f({10, 2, 1}, {1, 10, 5}))
