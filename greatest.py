a=int(input("enter the 1st nnumber:"))
b=int(input("enter the 2nd nnumber:"))
c=int(input("enter the 3rd nnumber:"))
d=int(input("enter the 4th nnumber:"))

total_percentage=((a+b+c+d)/400)*100
print("total_percentage:",total_percentage)
if(a>b and a>c and a>d):
    print("a is greater :",a)
elif(b>c and b>d):
    print("b is greater:",b)
elif(c>d):
    print("c is grater than d:",c)
else:
    print(" d is greater:",d)