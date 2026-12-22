l=[5,6,7,11,8,9,10,17]
n=len(l)

temp=l[n-1]

for i in range(6,-1,-1):
    l[i+1]=l[i]

l[0]=temp

print(l)
