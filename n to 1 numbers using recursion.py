def fun(n,i):
    if n==0:
        return
    print(n)
    fun(n-1,i+1)

fun(4,1)

##def fun(n,i):
##    if i==0:
##        return
##    print(n)
##    fun(n-1,i-1)
##
##fun(4,4)

##
##def fun(n):
##    if n==0:
##        return
##    print(n)
##    fun(n-1)
##
##fun(4)
