l=list(map(int,input().split()))
i=len(l)-1
t=[]
r=[]

while i>=0:
    while len(t)!=0 and t[-1]<=l[i]:
        t.pop()

    if len(t)==0:
        r.append(-1)
    else:
        r.append(t[-1])

    t.append(l[i])
    i-=1

r.reverse()
print(r)
     
        
        
