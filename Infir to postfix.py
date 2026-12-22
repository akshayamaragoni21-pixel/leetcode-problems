
s=input()
r=""
t=[]
d={'+':1,'-':1,'*':2,'/':2,'%':2,'^':3}

for ch in s:
    if ch.isalnum():
        r+=ch

    elif ch=='(':
        t.append(ch)

    elif ch==')':
        while t and t[-1]!='(':
            r+=t.pop()
        t.pop()

    else:
        while t and t[-1]!='(' and d[t[-1]]>=d[ch]:
            if ch=='^' and t[-1]=='^':
                break
            r+=t.pop()
        t.append(ch)

while t:
    r+=t.pop()

print(r)
