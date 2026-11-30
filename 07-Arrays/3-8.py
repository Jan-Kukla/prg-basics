arr = [2, 6, 4, 9, 7]

def star(n):
    text = f'{n}: '
    for i in range(n):
        text = f'{text}*'
    return text

for a in arr:
    print(star(a))