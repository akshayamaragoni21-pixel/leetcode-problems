
s1=[]
s2=[]

def enqueue(x):
    s1.append(x)
    print("after enqueue:",s2[::-1]+s1)

def dequeue():
    if len(s1)==0 and len(s2)==0:
        print("Queue is Empty")
    else:
        if len(s2)==0:
            while len(s1)>0:
                s2.append(s1.pop())
        print("dequeue:",s2.pop())
        print("after dequeue:",s2[::-1]+s1)

def seek(x):
    if x in s2[::-1]+s1:
        print("Element found")
    else:
        print("Element not found")

def display():
    print("Final queue:",s2[::-1]+s1)

def front_element():
    if len(s1)==0 and len(s2)==0:
        print("Queue is Empty")
    else:
        if len(s2)==0:
            while len(s1)>0:
                s2.append(s1.pop())
        print("front:",s2[-1])

nop=int(input())

for i in range(nop):
    a=list(map(int,input().split()))
    op=a[0]

    if op==1:
        enqueue(a[1])
    elif op==2:
        dequeue()
    elif op==3:
        seek(a[1])
    elif op==4:
        display()
    elif op==5:
        front_element()
    else:
        print("Invalid")
