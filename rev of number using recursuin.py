def fun(n,s):
    if n==0:
        return s
    s=s*10+(n%10)
    return fun(n//10,s)
r=fun(2345,0)
print(r)




def fun(n,d,s):
    if n==0:
        return s
    d=n%10
    s=s*10+d
    return fun(n//10,d,s)

r=fun(2345,0,0)
print(r)

