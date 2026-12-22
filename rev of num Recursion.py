##def fun(n,s):
##    while 1:
##        s=s+(n%10)
##        n=n//10
##        if n==0:
##            return s
##r=fun(2345,0)
##print(r)
   
def fun(n,s):
    if n==0:
        return s
    s=s+(n%10)
    return fun(n//10,s)
r=fun(2345,0)
print(r)
    
