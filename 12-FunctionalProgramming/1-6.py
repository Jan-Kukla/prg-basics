odleglosc = int(input("Wprowadź odległość w kilometrach: "))
godziny = int(input("Wprowadź liczbę godzin: "))
minuty = int(input("Wprowadź liczbę minut: "))

#def avg_speed(distance, hours, minutes):
#    czas = hours + (minutes / 60)
#    wynik = distance / czas
#    return wynik
avg_speed = lambda distance,hours,minutes: distance / (hours + minutes / 60)

print(f'Average speed: {avg_speed(odleglosc,godziny,minuty)} km/h')