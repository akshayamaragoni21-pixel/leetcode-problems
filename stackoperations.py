l=[]
top=-1

def push(x,top):
    top+=1
    l.append(x)
    print("after push:",l)
    return top

def pop(top):
    if top==-1:
        print("Stack is Empty")
    else:
        print("pop:",l[top])
        l.pop()
        top-=1
        print("after pop:",l)
    return top

def seek(top):
    if top==-1:
        print("Stack is Empty")
    else:
        print("seek:",l[top])

def display():
    print(l)

def top_element(top):
    if top==-1:
        print("Stack is Empty")
    else:
        print("top:",l[top])

def remove(top):
    if top==-1:
        print("Stack is Empty")
    else:
        l.pop(0)
        top-=1
        print("after remove:",l)
    return top

nop=int(input())

for i in range(nop):
    a=list(map(int,input().split()))
    op=a[0]

    if op==1:
        x=a[1]
        top=push(x,top)

    elif op==2:
        top=pop(top)

    elif op==3:
        seek(top)

    elif op==4:
        display()

    elif op==5:
        top_element(top)

    elif op==6:
        top=remove(top)

    else:
        print("Invalid")

print("Final stack:",l)


    

    
    
    

    
