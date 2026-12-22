def fun(l,t):
    if len(l)==0 or l[-1]<=t:
        l.append(t)
        return

    x=l.pop()
    fun(l,t)
    l.append(x)

l=[2,5,7,9]
t=6
fun(l,t)
print(l)
    
        
