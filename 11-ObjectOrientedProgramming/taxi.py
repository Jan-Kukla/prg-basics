class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km # value in € (e.g. €2)
        self.distance = 0
        self.fare = 0

    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    def print_receipt(self):
        print(f'Dystans: {self.distance}, Stawka: {self.rate_per_km}, Koszt: {self.fare}')

def main():
    # your program
    paragon1 = TaxiRide(100)
    paragon1.calculate_fare(30)
    paragon1.print_receipt()
    paragon2 = TaxiRide(50)
    paragon2.calculate_fare(50)
    paragon2.print_receipt()

if __name__ == "__main__":
    main()
