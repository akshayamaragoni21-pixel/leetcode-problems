##BRUTEFORCE APPROACH
##l = list(map(int, input().split()))
##
##r = []
##
##for i in range(len(l)):
##    count = 1
##    for j in range(i-1, -1, -1):
##        if l[j] < l[i]:
##            count += 1
##        else:
##            break
##    r.append(count)
##
##print(r)

## Without count
##l = list(map(int, input().split()))
##
##r = [1]*len(l)
##
##for i in range(len(l)):
##    for j in range(i-1, -1, -1):
##        if l[j] < l[i]:
##            r[i]+=1
##        else:
##            break
##        
##print(r)

l = list(map(int, input().split()))

t = []
r = []

for i in range(len(l)):
    while len(t) > 0 and l[t[-1]] <= l[i]:
        t.pop()

    if len(t) == 0:
        r.append(-1)
    else:
        r.append(t[-1])

    t.append(i)

print(r)






