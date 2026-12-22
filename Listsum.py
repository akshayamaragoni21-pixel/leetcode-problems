l=list(map(int,input().split()))

for i in range(len(l)):
    s=0
    for j in range(i,len(l)):
        s+=l[j]
        print(s,end=" ")
    print()
