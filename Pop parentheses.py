s=input()
t=[]
c=0
d={"{":"}","(":")","[":"]"}

for i in range(len(s)):
    if s[i] in "({[":
        t.append(s[i])

    elif s[i] in ")}]":
        if len(t)>0 and d[t[-1]]==s[i]:
            t.pop()
        else:
            c+=1

c+=len(t)
print(c)

    
