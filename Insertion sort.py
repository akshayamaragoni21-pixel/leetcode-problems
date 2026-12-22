##l=list(map(int,input().split()))
##for i in range(1,len(l)):
##    p=l[i]
##    for j in range(i-1,-1,-1):
##        if l[j]>p:
##            j[j+1]=l[j]
##            l[j]=p
##        else:
##            break
##print(l)


l=list(map(int,input().split()))

for i in range(1,len(l)):
    f=0
    t=l[i]
    for j in range(i-1,-1,-1):
        if l[j]>t:
            l[j+1]=l[j]
            p=j
            f=1
        else:
            break
    if f==1:
        l[p]=t

print(l)



                
            
