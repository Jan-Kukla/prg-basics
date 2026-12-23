class Phone():
    def __init__(self):
        self.uzywany = uzywanie()
        self.wyciszony = wyciszenie()
        self.wylaczony = wylaczenie()

    def gra(self):
        gransko = granie()

    def szukanie(self):
        szukansko = szukanie()

    def laczenie(self):
        laczansko = laczenie()

class uzywanie():
    def __init__(self,czy_uzywam):
        self.czy_uzywam = False

    def uzywam(self):
        self.czy_uzywam = True

class wyciszenie():
    def __init__(self,czy_wyciszam):
        self.czy_wyciszam = False

    def wyciszam(self):
        self.czy_wyciszam = True

class wylaczenie():
    def __init__(self,czy_wylaczony):
        self.czy_wulaczam = False

    def wylaczam(self):
        self.czy_wylaczam = True

class granie():
    def __init__(self,czy_gram):
        self.czy_gram = False

    def gram(self):
        self.czy_gram = True

class szukanie():
    def __init__(self,czy_szukam):
        self.czy_gram = False

    def szukam(self):
        self.czy_szukam = True

class laczenie():
    def __init__(self,czy_lacze):
        self.czy_lacze = False

    def lacze(self):
        self.czy_lacze = True

smartfon = Phone()
print(smartfon.uzywany.)
print(smartfon.wyciszony)
print(smartfon.wylaczony)