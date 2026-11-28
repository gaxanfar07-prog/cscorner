n=[]
s=0
l=0
for i in range(0,102):
    if i%7==0 or i%17==0:
        n.append(i)
        s+=i

        if i>l:
            l=i
            print(n)
            print(s)
            print(l)