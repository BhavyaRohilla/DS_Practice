def palindome_helper(s1,start,end):
    if start<=end:
        return True

    if s1[start]!=s1[end]:
        return False

    return palindome_helper(s1,start+1,end-1)

s1="nitin"
print(palindome_helper(s1,0,len(s1)-1))
