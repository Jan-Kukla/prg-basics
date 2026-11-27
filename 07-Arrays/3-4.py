arr = [-15, 8, -31, 47, -2, 19]
max = 0
min = 0
for i in range(len(arr)):
    if arr[i] > max:
        max = arr[i]
    if arr[i] < min:
        min = arr[i]
print("minimum: ",min)
print("maximum: ",max)