lista = [508,500,512,499,492,511,503,476,501,509]

def gorna():
    def funkcja(listowie):
        odtego = list(filter(lambda x: x<=510 and x >= 490,listowie))
        return odtego
    return(funkcja)

pierw = gorna()
co = pierw(lista)
odp = len(co) / len(lista) * 100
print(f'{odp} % poprawnych')