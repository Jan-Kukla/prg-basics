def compare(array1, array2):
    czy = ""
    if array1 == array2:
        czy = "the same"
    else:
        czy = "not the same"
    odp = f"Array1: {array1} Array2: {array2} Comparison: arrays are {czy}"
    return odp

print(compare(["water","book","sky"],["water","book","sky"]))
print(compare([True,False],[True,False,True]))
print(compare([5,3,1],[5,3,1]))
print(compare([3,2,1],[3,2]))