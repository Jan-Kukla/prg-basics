# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
   ile = 0
   for i in range(len(seats)):
      for j in range(len(seats[i])):
         ile += 1
   return ile

def seats_available(seats):
    ile = 0
    for i in range(len(seats)):
        for j in range(len(seats[i])):
            if seats[i][j] == "A":
                ile += 1
    return ile

def seats_booked(seats):
    ile = 0
    for i in range(len(seats)):
        for j in range(len(seats[i])):
            if seats[i][j] == "B":
                ile += 1
    return ile

def seat_status(seats, row, place):
   status = seats[row][place]
   return status

print('CINEMA INFORMATION TABLE')
print('Total seats:',seats_total(cinema_seats))
print('Seats available:',seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', seat_status(cinema_seats,0,0))
print('Seat in row 5, place 5:', seat_status(cinema_seats,4,4))
print('Seat in row 3, place 5:', seat_status(cinema_seats,2,4))