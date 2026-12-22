l="abaccdeeefeeda"
k,i,j,mx = 3,0,0,0
d={}

while j<len(l):
    d[l[j]]=d.get(l[j],0)+1

    while len(d)>k:
        d[l[i]]-=1

        if d[l[i]]==0:
            d.pop(l[i])

        i+=1

    if len(d)==k:
        mx=max(mx,j-i+1)

    j+=1

print(mx)




