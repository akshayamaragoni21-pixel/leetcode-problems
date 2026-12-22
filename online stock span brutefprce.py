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



l = list(map(int, input().split()))

r = [-1]*len(l)

for i in range(len(l)):
    for j in range(i-1, -1, -1):
        if l[j] > l[i]:
            r[i] = j
            break
        
print(r)

