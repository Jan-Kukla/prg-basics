def hotel_list(hotels):
    nazwy = []
    for hotel in hotels:
        nazwy.append(hotel["name"])
    return nazwy

def avg_price(hotels):
    srednia = 0
    licznik = 0
    for hotel in hotels:
        srednia += hotel["price"]
        licznik += 1
    srednia = round(srednia / licznik,0)
    return srednia

hotels_in_Krakow = [
   {"name":"Sky","price":320.00},
   {"name":"Metropol","price":480.00},
   {"name":"New Port","price":420.00},
   {"name":"Aparthotel","price":390.00}
]

hotels_in_Sopot = [
   {"name":"Focus","price":510.00},
   {"name":"Aqua","price":345.00},
   {"name":"La Boutique","price":390.00},
   {"name":"Marina","price":410.00}
]

print(f'Hotels in Krakow: {hotel_list(hotels_in_Krakow)}')
print(f'Average hotel price in Krakow: {avg_price(hotels_in_Krakow)}')
print(f'Hotels in Sopot: {hotel_list(hotels_in_Sopot)}')
print(f'Average hotel price in Sopot: {avg_price(hotels_in_Sopot)}')
if avg_price(hotels_in_Sopot) < avg_price(hotels_in_Krakow):
    tansze = "Sopot"
else:
    tansze = "Krakow"
print(f'Cheaper hotels in: {tansze}')