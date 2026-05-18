# Implement matrix multiplication using nested loops.

mat1 = [[2 ,4],
           [3,5]]
mat2 = [[1,2],
           [2,4]]
print("matrix 1")
for i in range(len(mat1)):
    for j in range(len(mat2)):
        print( mat1[i][j],end =' ')
    print(' ')

print("matrix 2")
for i in range(len(mat2)):
    for j in range(len(mat2)):
        print(mat2[i][j],end =' ')
    print(' ')

print("multiplecation of both matrix")
res = []
for i in range(len(mat1)):
    row = [0] * len(mat2[0])
    res.append(row)
for i in range(len(mat1)):
    for j in range(len(mat2[0])):
        for h in range(len(mat2)):
    
            res[i][j] += mat1[i][h] * mat2[h][j]
for i in range(len(res)):
    for j in range(len(res)):
        print(res[i][j],end=" ")
    print('')
   