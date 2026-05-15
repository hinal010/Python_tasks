# sum of the nested list elements

matrix1 = [ [1 , 0 , 0 , 1 ], [1 , 1, 2, 1 ] ,[1 , 3, 1, 0 ] ,[1 , 1,  1 ,1] ]

sum =0
for i in range(1,3):
    for j in range(1,3):
        sum += matrix1[i][j]
print("sum =",sum)
    