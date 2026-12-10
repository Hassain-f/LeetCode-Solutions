n = int(input("ENTER THE SIZE OF THE ARRAY: "))
nums = list(map(int, input("ENTER THE ARRAY ELEMENTS separated by spaces: ").split()))
present = int(input("ENTER THE TARGET ELEMENT: "))

for i in range(n):
    if nums[i] == present:
        print("The present element is:", i+1)
        break
else:
    print("The elements absent")
