def power(num,p):
    if p==0:
        return 1
    ans = power(num,p-1)
    ans *=num
    return ans

print(power(2,1))