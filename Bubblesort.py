l=list(map(int,input().split()))
for i in range(len(l)//2):
    for j in range(len(l)-1-i):
        if l[j] > l[j+1] :
            l[j],l[j+1]=l[j+1],l[j]

        
print(l)
