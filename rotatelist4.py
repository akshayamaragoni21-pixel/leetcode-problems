l=list(map(int,input().split()))
n=int(input())
for j in range(n):
    x=l[0]
    for i in range(len(l)-1):
        l[i]=l[i+1]
    l[-1]=x
print(l)
