l=list(map(int,input().split()))
t=[]
for i in range(len(l)):
    for j in range(i):
        if l[i]<l[j]:
            t.append(l[j])
            break
    else:
        t.append(-1)
print(t)
