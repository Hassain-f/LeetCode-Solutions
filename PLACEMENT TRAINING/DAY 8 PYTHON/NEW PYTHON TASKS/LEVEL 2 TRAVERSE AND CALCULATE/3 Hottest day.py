temperatures = [31, 29, 34, 36, 30]
highest = temperatures[0]

for temperature in temperatures:
    if temperature > highest:
        highest = temperature

print(highest)  # 36
