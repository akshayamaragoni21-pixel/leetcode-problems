l=list(map(int,input().split()))
d = {}
for i in l:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
r = []

for i in range(0, len(l)):
    ans = -1
    for j in range(i+1, len(l)):
        if d[l[j]] > d[l[i]]:
            ans = l[j]
            break
    r.append(ans)

print(r)

