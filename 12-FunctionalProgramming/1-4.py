ms = 35

ms_to_kmh = lambda ms: ms * 36 / 10

odp = ms_to_kmh(ms)

print(f'{ms} m na sekundę to {odp} km na godzinę.')