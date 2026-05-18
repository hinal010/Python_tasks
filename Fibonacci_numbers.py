# Write a function fibonacci(n) that returns the first n Fibonacci numbers as a list
n = int(input("enter the number : "))


def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2) 

lst=[]
for i in range(n):
    lst.append(fibonacci(i))


print(f" {n} fibonacci numbers list :", lst)