import random

class termometr:

    def __init__(self):
        self.wlaczony = False
        self.temperatura = 0

    def wlacz(self):
        self.wlaczony = True
        self.temperatura = random.randint(34,42)

    def wylacz(self):
        self.wlaczony = False

    def status(self):
        return f'Temperatura: {self.temperatura} stopni'