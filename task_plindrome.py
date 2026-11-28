a=input("enter some string: ")
if a == a[ : :-1 ]:
    print("palindromr")
else:
    print("not palindrome")

    #2nd task

    a="20"
    b="30"
    c=int(a) + int(b)
    print(c)

    #3rd task

text="i am learning python"
word=text.split()
rev=" "
for i in word[2]:
  rev=i + rev

word[2]=rev
print(" ".join(word))
