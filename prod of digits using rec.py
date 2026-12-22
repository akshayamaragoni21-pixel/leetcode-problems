def fun(n):
    p=1
    while True:
        p=p*(n%10)
        n=n//10
        if n==0:
            return p
r=fun(4721)
print(r)
    
