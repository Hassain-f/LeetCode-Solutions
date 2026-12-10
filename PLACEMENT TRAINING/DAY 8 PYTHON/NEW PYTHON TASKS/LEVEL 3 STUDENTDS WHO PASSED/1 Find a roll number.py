roll_numbers = [101, 105, 102, 108 , 103]
target=int(input("Enter a target Element:"))

if target in roll_numbers:
        print(roll_numbers.index(target)+1)
else:
        print("not presented")
