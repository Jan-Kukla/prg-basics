###
# Returns the name of the day of the week for a given day number (1-Monday ... 7-Sunday)
#
def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return weekdays[n-1]

odp1 = weekday(1)
odp2 = weekday(4)
odp3 = weekday(7)
print(odp1," ",odp2," ",odp3)