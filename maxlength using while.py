l=[5,2,2,1,0,5,2,3,5,5]
k=10
c=0
s=0
i=0
j=0
mx=0
while j<len(l):
    s+=l[j]
    while s>k:
        s=s-l[j]
        i+=1
    if s<=k:
        if s==k:
            c+=1
            mx=max(mx,j-i+1)
        j+=1
            
print(mx)
#(5,2,2,1,0)=5
