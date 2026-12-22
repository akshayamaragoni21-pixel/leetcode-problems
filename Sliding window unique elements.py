l=list(map(int,input().split()))
k=int(input())

for i in range(len(l)-k+1):
    d={}

    for j in range(i,i+k):
        if l[j] in d:
            d[l[j]]+=1
        else:
            d[l[j]]=1

    if all(d[x]==1 for x in d):
        print("unique")
        print(d)
    else:
        continue

    
        

        
