def sumOfNaturalTillN(n):
    if n==1:
        return 1

    return n+sumOfNaturalTillN(n-1)

print(sumOfNaturalTillN(5))