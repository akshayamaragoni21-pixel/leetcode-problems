l=[5,6,7,11,8,9,10,17]
n=len(l)

temp=l[0]

for i in range(1,len(l)):
    l[i-1]=l[i]

l[n-1]=temp

print(l)
