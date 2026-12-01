def factorial(n):
    smallAns=factorialFour(n-1)
    ans=n*smallAns
    return ans

def factorialFour(n):
    smallAns=factorialThree(n-1)
    ans=n*smallAns
    return ans

def factorialThree(n):
    smallAns=factorialTwo(n-1)
    ans=n*smallAns
    return ans

def factorialTwo(n):
    smallAns=factorialOne(n-1)
    ans=n*smallAns
    return ans

def factorialOne(n):
    return 1

print(factorial(5))