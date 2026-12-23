class rachunek:
    def __init__(self,numer):
        self.numer = numer
        self.saldo = 0

    def wplac(self,kwota):
        self.saldo += kwota

    def wyplac(self,kwota):
        if kwota <= self.saldo: 
            self.saldo -= kwota
        else:
            print("Niewystarczające środki na rachunku.")

    def info(self):
        print(f'Bank Account No: {self.numer}')
        print(f'Balance: PLN {self.saldo}')