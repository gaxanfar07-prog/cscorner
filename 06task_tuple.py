student=("abid","hmt",26,"datascience")
student=(student[0],"rajbagh",student[2],"wdp")
print(student)

##2nd method
student=("abid","hmt",26,"datascience")
l1=list(student)
l1[1]="rajbagh"
l1[3]="wdp"
student=tuple(l1)
print(student)
