a = [10, 20, 30, 40, 50, 60, 70]

key = int(input("Enter the element to search: "))

low = 0
high = len(a) - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if a[mid] == key:
        print("Element found at index", mid)
        found = True
        break

    elif a[mid] < key:
        low = mid + 1

    else:
        high = mid - 1

if not found:
    print("Element not found")
