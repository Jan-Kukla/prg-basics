wyniki = [37,51,44,23,78,92,39,84,83,51]

def min_pts(limit):
   return lambda pts: pts>=limit

kursy = [70,40,30]

for kurs in kursy:
   przechodza = list(filter(min_pts(kurs),wyniki))
   print(f'Min {kurs} pts: {przechodza}')