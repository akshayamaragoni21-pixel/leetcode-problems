s=input()
i=0
j=0
mx=0
d={}
while i<len(s):
    while j<len(s):
        if s[j] in d:
            d[s[j]]+=1
        else:
            d[s[j]]=1

        if len(d)==(j-i+1):
            mx=max(mx,(j-i+1))
            j+=1
        else:
            d[s[i]]-=1
            i+=1
    break

print(mx)


