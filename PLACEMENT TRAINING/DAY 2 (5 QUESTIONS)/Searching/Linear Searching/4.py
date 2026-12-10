nums = [10, 20 ,20, 30, 20, 40, 20]
target = 20

count = 0

for i in range(len(nums)):
    if nums[i] == target:
        count = count + 1

print(count)
