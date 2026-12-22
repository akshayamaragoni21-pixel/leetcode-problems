

s=input()
t=[]
for i in range(len(s)):
    if s[i] in "[" :
        t.append(i)
    elif s[i] in "]":
        print("opening index:", t.pop(),"closing index:",i)
    
    
