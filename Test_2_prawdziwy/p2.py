def f(arr):
    tablica = sorted(arr)
    roznica = tablica[-1] - tablica[0] 
    return roznica

if __name__ == "__main__":
    print(f([7,4,9]))
    print(f([2,12,8]))
    print(f([-5,10,0]))