
l=[4,1,2,4,3,6,5,7,6]
lm=[]
rm=[]
array=[]
list=[]

# Left maximum
for i in range(len(l)):
    if len(lm)==0:
        lm.append(l[i])
    else:
        lm.append(max(lm[i-1],l[i]))

print("left max : ",lm)

# Right maximum
for i in range(len(l)-1,-1,-1):
    if len(rm)==0:
        rm.append(l[i])
    else:
        rm.append(max(rm[len(rm)-1],l[i]))

rm.reverse()
print("right max : ",rm)

# Water trapped
for i in range(len(l)):
    array.append(min(lm[i],rm[i]))
    list.append(array[i]-l[i])

print("Array:",array)
print("List:",list)
print("sum:",sum(list))



    
    
            
            
    
