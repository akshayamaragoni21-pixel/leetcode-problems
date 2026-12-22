p=1
def fun(n):
    global p
    if n==0:
        return p
    p=p*n
    return fun(n-1)
n=int(input())
a=fun(n)
print(a)
      
    
