n = int(input("ENTER THE SIZE OF THE ARRAY: "))
nums = list(map(int, input("ENTER THE ARRAY ELEMENTS separated by spaces: ").split()))
target = int(input("ENTER THE TARGET ELEMENT: "))

for i in range(n):
    if nums[i] == target:
        print("The targeted element position is:", i+1)
        break
else:
    print("The targeted elements position is not there")
