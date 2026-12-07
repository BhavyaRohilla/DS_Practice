def reverse_string(s):
    if len(s)==0:
        return ""
    return reverse_string(s[1:]) + s[0]
print(reverse_string("hello "))


'''
reverse_string(hello)
reverse_string(ello)
reverse_string(llo)
reverse_string(lo)
reverse_string(o)
reverse_string('')
'''

def remove_chracter(s1,ch):
    if len(s1)==0 or s1=='':
        return s1
    smallAns = remove_chracter(s1[1:],ch)
    if s1[0]==ch:
        return smallAns
    else:
        return s1[0]+smallAns

s1="abzczz"
print(remove_chracter(s1,'z'))