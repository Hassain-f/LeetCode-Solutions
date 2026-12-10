array=[5,2,4,1,3]

for i in range(len(array)):
    
    min_index=i
    
    for j in range(i+1,len(array)):
        
        if array[j]<array[min_index]:
            
            min_index=j
            
    array[i],array[min_index]=array[min_index],array[i]
    
    print("Step :",i+1,array)
    
print("THE FINAL SELECTION SORT",array)
