q=[]
def push(x):
    q.append(x)
    for i in range(len(q)-1):
        q.append(q.pop(0))
    print("after push:",q)

def pop():
    if len(q)==0:
        print("Stack is Empty")
    else:
        print("pop:",q.pop(0))
        print("after pop:",q)

def seek():
    if len(q)==0:
        print("Stack is Empty")
    else:
        print("seek:",q[0])

def display():
    print(q)

def top_element():
    if len(q)==0:
        print("Stack is Empty")
    else:
        print("top:",q[0])

nop=int(input())

for i in range(nop):
    a=list(map(int,input().split()))
    op=a[0]

    if op==1:
        x=a[1]
        push(x)

    elif op==2:
        pop()

    elif op==3:
        seek()

    elif op==4:
        display()

    elif op==5:
        top_element()

    else:
        print("Invalid")

print("Final stack:",q)
