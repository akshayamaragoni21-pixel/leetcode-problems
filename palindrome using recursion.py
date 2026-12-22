
rev=0

def fun(n):
    global rev
    if n==0:
        return
    rev=rev*10+(n%10)
    fun(n//10)

n=474
fun(n)

if n==rev:
    print("true")
else:
    print("false")
