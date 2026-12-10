numbers = [12, 7, 9, 20, 5, 8]
even_count = 0
odd_count = 0

for number in numbers:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even:", even_count)  # 3
print("Odd:", odd_count)    # 3
