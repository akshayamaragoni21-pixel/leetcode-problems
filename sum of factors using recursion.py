
s=0
def fun(n,i):
    global s
    i=1
    if i>n:
        return s
    if n%i==0:
        print(i)
        s=s+i
    return fun(n,i+1)
n=int(input())
a = fun(n,1)
print(a)


