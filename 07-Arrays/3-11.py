def bubblesort(array):
    n = len(array)
    for i in range(n):
        for j in range(n-1):
            if array[j] > array[j+1]:
                pierwsze = array[j]
                drugie = array[j+1]
                array[j] = drugie
                array[j+1] = pierwsze
    return array

arr1 = [5,8,1,3,9]
arr2 = [3,4,9,2,5]
arr3 = [9,6,1]
print(bubblesort(arr1))
print(bubblesort(arr2))
print(bubblesort(arr3))