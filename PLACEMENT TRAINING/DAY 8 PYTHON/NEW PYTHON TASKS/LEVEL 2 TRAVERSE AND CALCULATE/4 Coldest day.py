temperatures = [31, 29, 34, 36, 30]
lowest = temperatures[0]

for temperature in temperatures:
    if temperature < lowest:
        lowest = temperature

print(lowest)  
