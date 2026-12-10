values = list(map(int, input("Enter numbers separated by spaces: ").split()))
target = int(input("Enter the number to find: "))

for position, value in enumerate(values, start=1):
    if value == target:
        print("position:",position, "value:",value)
