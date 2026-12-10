rows=int(input("Enter the size of row:"))
cols=int(input("Enter the size of cols:"))
arr=[]
for i in range(rows):
    row=[]
    for j in range(cols):
        num=int(input("Enter the array value:"))
        row.append(num)

    arr.append(row)
    
print("2D ARRAY:")

for i in range(rows):
        for j in range(cols):
              print (arr[i][j],end="  ")
           
        print()
