q1=[]
q2=[]

def push(x):
    q2.append(x)

    while len(q1)>0:
        q2.append(q1.pop(0))

    while len(q2)>0:
        q1.append(q2.pop(0))

    print("after push:",q1)

def pop():
    if len(q1)==0:
        print("Stack is Empty")
    else:
        print("pop:",q1.pop(0))
        print("after pop:",q1)

def seek():
    if len(q1)==0:
        print("Stack is Empty")
    else:
        print("seek:",q1[0])

def display():
    print(q1)

def top_element():
    if len(q1)==0:
        print("Stack is Empty")
    else:
        print("top:",q1[0])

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

print("Final stack:",q1)S
