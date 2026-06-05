

def non_square(rows,cols) :
 
 arr=[] 

 for i in range(rows):

    row = list(map(int,input().split()))

    if len(row)!= cols:
        print("Error :- enter valid number of elements")

        exit()
    
    arr.append(row)

 print(arr)

def square(rows,cols):
   
   sum_1 = 0
   sum_2 = 0
   
   arr = []
   for i in range(rows):

    row = list(map(int,input().split()))

    if len(row)!= cols:
        print("Error :- enter valid number of elements")
        exit()
    
    arr.append(row)


   
   for i in range(rows):
      for j in range(cols):
         if i==j :
            sum_1+=arr[i][j]
         if i+j == rows-1:
            sum_2+=arr[i][j]

   print("Primary diagonals sum = ",sum_1)
   print("Secondary diagonals sum = ",sum_2)

rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

if rows != cols:
    non_square(rows,cols)

else:
   square(rows,cols)    