l=[5,9,7,2,6,4,10,11]
p1=1
p2=5
temp=l[p1]
for i in range((p1+1),(p2+1)):
    l[i-1]=l[i]
l[p2]=temp
print(l)
    
