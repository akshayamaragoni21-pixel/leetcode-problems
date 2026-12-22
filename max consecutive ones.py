l=[0,0,1,0,0,1,1,0,1]
k=2
i=0
j=0
mx=0

while j<len(l):
    if l[j]==0:
        k-=1

    if k<0:
        if l[i]==0:
            k+=1
        i+=1

    mx=max(mx,j-i+1)
    j+=1

print(mx)
