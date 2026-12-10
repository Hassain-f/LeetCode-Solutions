arr = [10, 20, 30, 40, 50]

largest = arr[0]

for i in range(len(arr)):
    if arr[i] > largest:
        largest = arr[i]

second = arr[0]

for i in range(len(arr)):
    if arr[i] < largest and arr[i] > second:
        second = arr[i]

print("Second largest element:", second)
