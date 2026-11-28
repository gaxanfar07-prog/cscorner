# def printMessage():
#     print('hello world')

# printMessage()

# def name():
#     print('gazanfar')

# name()
# name()
# name()
# name()

# def sum():
#     a=10
#     b=20
#     print(a+b)


# def stringchecking():
#     a=input('enter a word to check wheather is a palindrom or not: ')
#     if a==a[::-1]:
#         print('plandrome')
#     else:
#         print('not plandrome')


# # def primenumber():
#     status=True
#     num=int(input("enter a number  "))
#     if num==1:
#      for i in range(2,int(num/2)):
#         if num%i==0:
#           status=False
#           break
#     if status==True:
#         print('it is prime')
#     else:
#         print('not prime')


# def primeNumber():
#     status=True
#     num=int(input('enter a number:  '))

#     if num<=1:
#         status=False
#     else:
#         i=2
#         while i<= num//2:
#           if num%i==0:
#             status=False
#             break
#           i=i+1
#     if (status==True):
#             print('prime')
#     else:
#          print('not prime')


# def marks(a,b,c,d,e):
#     print(a+b+c+d+e)

# marks(50,55,67,90,72)

# def sum(a,b):
#     result=a+b
#     return result
# print(sum(40+90))


# def number(a):
#     if a<0:
#         return "negative"
#     if a==0:
#         return 'zero'
#     else:
#      return  'positive'
    
# print(number(-10))

def summation(*a):
    return a
sum=0
for i in range(0,101):
    a=summation(i)
    sum=sum+a[0]
print(sum)
    
 
