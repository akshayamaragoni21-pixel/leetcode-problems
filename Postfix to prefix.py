s=input()
t=[]

for i in s[::-1]:
    if i.isalnum():
        t.append(i)

    else:
        a=t.pop()
        b=t.pop()
        t.append(i+a+b)

print("Postfix string:",t[-1])
