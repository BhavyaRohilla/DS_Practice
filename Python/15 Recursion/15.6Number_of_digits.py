def number_of_digits(n):
    if n>=1 and n<=9:
        return 1
    elif n==0:
        return 1
    
    return 1+number_of_digits(n//10)

number_of_digits(12134)




'''
1234/10=123
123/10=12
12/10=1
1-9 = 1
'''