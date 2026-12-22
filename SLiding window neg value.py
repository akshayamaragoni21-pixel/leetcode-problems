
l=[3,-1,-2,12,-3,0,4,1,-1,2,-3,4]
k=int(input())

r=[]
t=[]

for i in range(k):
    if l[i]<0:
        t.append(l[i])

for i in range(k,len(l)):

    if len(t)>0:
        r.append(t[0])
    else:
        r.append(0)

    if l[i-k] in t:
        t.remove(l[i-k])

    if l[i]<0:
        t.append(l[i])

if len(t)>0:
    r.append(t[0])
else:
    r.append(0)

print(r)    
