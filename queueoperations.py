l=[]
front=0
rear=-1

def enqueue(x,rear):
    rear+=1
    l.append(x)
    print("after enqueue:",l)
    return rear

def dequeue(front,rear):
    if front>rear:
        print("Queue is Empty")
    else:
        print("dequeue:",l[front])
        front+=1
        print("after dequeue:",l[front:rear+1])
    return front,rear

def seek(front,rear):
    if front>rear:
        print("Queue is Empty")
    else:
        print("seek:",l[front])

def display(front,rear):
    print(l[front:rear+1])

def front_element(front,rear):
    if front>rear:
        print("Queue is Empty")
    else:
        print("front:",l[front])

def remove(front,rear):
    if front>rear:
        print("Queue is Empty")
    else:
        print("removed:",l[rear])
        rear-=1
        print("after remove:",l[front:rear+1])
    return front,rear

nop=int(input())

for i in range(nop):
    a=list(map(int,input().split()))
    op=a[0]

    if op==1:
        x=a[1]
        rear=enqueue(x,rear)

    elif op==2:
        front,rear=dequeue(front,rear)

    elif op==3:
        seek(front,rear)

    elif op==4:
        display(front,rear)

    elif op==5:
        front_element(front,rear)

    elif op==6:
        front,rear=remove(front,rear)

    else:
        print("Invalid")

print("Final queue:",l[front:rear+1])
