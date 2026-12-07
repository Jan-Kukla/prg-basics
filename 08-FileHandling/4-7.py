import re
z_klawiatury = input("Wprowadź text: ")
samoglowki = re.findall('[aeyiąęuoóAEYUOÓIĄĘ]',z_klawiatury)
ile = len(samoglowki)
print(f'Jest {ile} samoglosek.')