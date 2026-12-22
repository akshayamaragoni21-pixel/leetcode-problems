l = [2,8,4,9,5,1,6]
t = []
p = [0]*len(l)
q = [0]*len(l)
area = 0

# Previous smaller element
for i in range(len(l)):
    while len(t)>0 and l[t[-1]] >= l[i]:
        t.pop()

    if len(t)==0:
        p[i] = i
    else:
        p[i] = i-t[-1]-1

    t.append(i)

t = []

# Next smaller element
for i in range(len(l)-1,-1,-1):
    while len(t)>0 and l[t[-1]] >= l[i]:
        t.pop()

    if len(t)==0:
        q[i] = len(l)-i-1
    else:
        q[i] = t[-1]-i-1

    t.append(i)

# Calculate area
for i in range(len(l)):
    w = p[i]+q[i]+1
    a = l[i]*w
    area = max(area,a)

print(area)
