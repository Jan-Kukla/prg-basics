def f(n):
    ciag = ""
    if n < 1:
        return ""
    else:
        for l in range(1,n + 1):
            ciag += str(l)
        return ciag

if __name__ == "__main__":
    print(f(4))
    print(f(11))
    print(f(0))