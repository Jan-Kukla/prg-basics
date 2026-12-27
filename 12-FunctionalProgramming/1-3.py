ms = 35

def ms_to_kmh(ms):
    odp = ms * 36 / 10
    return odp

obliczenia = ms_to_kmh(ms)
print(f'{ms} m na sekundę to {obliczenia} km na godzinę.')