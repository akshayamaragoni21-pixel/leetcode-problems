s=input()
t=[]
for i in range(len(s)):
    if len(t)==0 or t[-1]!=s[i]:
        t.append(s[i])
    else:
        t.pop(-1)
print(t)
    
