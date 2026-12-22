
def fun(i,l,t):
    if i==len(l):
        print(t)
        return 
    #include
    t.append(l[i])
    fun(i+1,l,t)

    #exclude
    t.pop()
    fun(i+1,l,t)

l=[1,2,3,4]
t=[]
fun(0,l,t)

    
