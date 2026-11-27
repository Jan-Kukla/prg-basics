def sortowanie_babelkowe(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-1):
            if arr[j] > arr[j+1]:
                pierwsze = arr[j]
                drugie = arr[j+1]
                arr[j] = drugie
                arr[j+1] = pierwsze
    return arr

car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
bank_transactions = [-150, -20, 300, -45, -60, 500, -120]

print(car_fuel_consumption)
posortowane_car_fuel_consumption = sortowanie_babelkowe(car_fuel_consumption)
print(posortowane_car_fuel_consumption)
print(bank_transactions)
posortowane_bamk_transactions = sortowanie_babelkowe(bank_transactions)
print(posortowane_bamk_transactions)