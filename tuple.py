a= "python "
print(tuple(a))

a=1,9,4,3,6,7,5
print(sorted(a,reverse=True))

t1=20,30,40
t2=1,2,3,4
t3=t1+t2
print(t3)  #tupple concatenation

a=(1,2,3,(4,5,6,(7,8,9)))

print(a[0:3]+a[3][0:3]+a[3][3][:])