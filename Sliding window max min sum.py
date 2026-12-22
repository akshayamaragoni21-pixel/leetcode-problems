l=list(map(int,input().split()))
k=int(input())

max_sum=0
s=0
p=1 

for i in range(k):
    s += l[i]
    p *= l[i]

max_sum=s
min_sum=s
print("product",p)

for i in range(k,len(l)):
    s += l[i]-l[i-k]
    p = p//l[i-k]
    p *= l[i]
    
    max_sum=max(max_sum,s)
    min_sum=min(min_sum,s)
    print("product",p)

print(max_sum,min_sum)
    
    
