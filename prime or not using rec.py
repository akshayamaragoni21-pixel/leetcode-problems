def isprime(n,i):
    if i>n//2:
        return "true"
    if n%i==0:
        return "false"
    return isprime(n,i+1)
    
a = isprime(12,2)
print(a)

