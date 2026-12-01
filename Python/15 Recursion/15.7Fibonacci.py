def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1

    return fibonacci(n-1)+fibonacci(n-2)

print(fibonacci(6))



'''
0 1 2 3 4 5 6  7 8  9
0 1 1 2 3 5 8 13 21 34

f(n)=f(n-1)+f(n-2)
f(6)=f(6-1)+f(6-2)
'''