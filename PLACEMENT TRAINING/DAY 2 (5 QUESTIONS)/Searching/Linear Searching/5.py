nums = [10, 20 ,20, 30, 20, 40, 20]
target = int(input("Enter the TARGETED element: "))

for i in range(len(nums)):
    if nums[i] == target:
        print("THE POSITION OF THE TARGETED ELLMENT:",i+1)
       
