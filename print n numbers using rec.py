##def fun(n):
##    i=1
##    while True:
##        print(i)
##        i+=1
##        if i>n:
##            break
##    return
##n=int(input())
##r=fun(n)
##print(r)

##
##def fun(n):
##    if n==0:
##        return
##    print(t-n)
##    fun(n-1)
##n=int(input())
##t=n+1
##fun(n)


##def fun(n):
##    if n==0:
##        return
##    fun(n-1)
##    print(n)
##    return
##n=int(input())
##a=fun(n)


def fun(n):
    if n==0:
        return n+1
    t=fun(n-1)
    return t+n
n=int(input())
a=fun(n)
print(a)

