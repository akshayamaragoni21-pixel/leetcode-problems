
l=list(map(int,input().split()))
k=int(input())

for i in range(len(l)-k+1):
    sum=0
    for j in range(i,i+k):
        sum=sum+l[j]
    print(sum)

    
