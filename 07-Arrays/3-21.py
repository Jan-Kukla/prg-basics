arr = [7,9,2,4,5,6]
arr2 = [9,5,2]
ile = 0
for a in arr2:
    wystepuje = False
    for b in arr:
        if a == b:
            wystepuje = True
    if wystepuje:
        ile += 1
if ile == len(arr2):
    print("tak")
else:
    print("nie")