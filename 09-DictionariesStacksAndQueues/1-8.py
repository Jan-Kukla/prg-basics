price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}

wartosc_przed_obnizka = 0.00
for key,value in price_list.items():
    print(f'{key}: {value}')
    #print("test: ", wartosc_przed_obnizka)
    wartosc_przed_obnizka += value
    price_list[key] = round(value * 0.9,2)

print(f'Łączna wartosc przed obnizka: {round(wartosc_przed_obnizka,2)}')

wartosc_po_obnizce = 0
for key,value in price_list.items():
    print(f'{key}: {value}')
    wartosc_po_obnizce += value

print(f'Łączna wartosc po obnizce: {round(wartosc_po_obnizce)}')