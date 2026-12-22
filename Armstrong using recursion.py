       
s=0
l=len(str(153))

def fun(n):
    global s
    if n==0:
        return
    s=s+(n%10)**l
    fun(n//10)

n=153
fun(n)

if s==n:
    print("Armstrong")
else:
    print("Not Armstrong")
